import langextract as lx
import textwrap
from dotenv import load_dotenv

load_dotenv()

# Definieer de extractie taak voor maintenance reports
prompt = textwrap.dedent("""\
    Extract maintenance information from technical reports. Identify:
    - Equipment IDs (format L#####)
    - Defective parts that failed
    - Root causes of failures
    - Parts that were replaced
    - Failure modes (what stopped working)
    - Maintenance actions performed
    - Relationships between failures
    Use exact text. Link parts to equipment and causes to failures.""")

# Rijk voorbeeld met alle extractie types
examples = [
    lx.data.ExampleData(
        text="Machine L51234 shutdown due to bearing failure caused by blocked oil line. Replaced bearings and oil pump. Conveyor belt damaged during failure.",
        extractions=[
            lx.data.Extraction(
                extraction_class="equipment",
                extraction_text="L51234",
                attributes={"type": "machine", "status": "shutdown"}
            ),
            lx.data.Extraction(
                extraction_class="defect_part",
                extraction_text="bearing",
                attributes={"equipment": "L51234", "condition": "failed"}
            ),
            lx.data.Extraction(
                extraction_class="root_cause",
                extraction_text="blocked oil line",
                attributes={"caused_failure": "bearing", "type": "lubrication_issue"}
            ),
            lx.data.Extraction(
                extraction_class="replaced_part",
                extraction_text="bearings",
                attributes={"equipment": "L51234", "quantity": "multiple"}
            ),
            lx.data.Extraction(
                extraction_class="replaced_part",
                extraction_text="oil pump",
                attributes={"equipment": "L51234", "reason": "preventive"}
            ),
            lx.data.Extraction(
                extraction_class="defect_part",
                extraction_text="Conveyor belt",
                attributes={"equipment": "L51234", "condition": "damaged", "cause": "collateral"}
            ),
            lx.data.Extraction(
                extraction_class="failure_mode",
                extraction_text="shutdown",
                attributes={"equipment": "L51234", "severity": "complete"}
            ),
        ]
    )
]

# De drie maintenance reports
report_L51364 = """
Company: Industrial Systems B.V.
Report Title: Facility Maintenance Report
Reporting Period: Week 42, 2024
Prepared by: John de Vries
Date: October 21, 2024

1. Overview
Emergency maintenance performed on production line machine L51364 following unexpected shutdown.

2. Maintenance Summary
Task: Emergency repair L51364 | Date: Oct 19 | Completed by: Team A | Remarks: Motor failure detected

3. Outstanding Issues
- Vibration monitoring system requires calibration
- Secondary cooling pump showing wear signs

4. Equipment Status
Equipment L51364 | Condition: Operational after repair | Action Required: Monitor closely

5. Safety Concerns
Oil leak near motor housing created slip hazard. Area cleaned and marked.

6. Detailed Findings
Machine L51364 experienced catastrophic motor bearing failure at 14:32. Root cause analysis revealed inadequate lubrication due to blocked oil feed line. The blockage was caused by contamination from deteriorated seal material. Replaced motor bearings, oil pump, and all seals. The conveyor belt was also damaged during the failure and required replacement. Machine was down for 6 hours.

7. Conclusion
Machine restored to operation. Implement weekly lubrication checks.
"""

report_L51919 = """
Company: Industrial Systems B.V.
Report Title: Facility Maintenance Report
Reporting Period: Week 43, 2024
Prepared by: Maria Jansen
Date: October 28, 2024

1. Overview
Scheduled preventive maintenance on packaging machine L51919 with unexpected findings.

2. Maintenance Summary
Task: Preventive maintenance L51919 | Date: Oct 26 | Completed by: Team B | Remarks: Multiple issues found

3. Outstanding Issues
- Pneumatic system pressure drops intermittently
- Control panel display showing error codes sporadically

4. Equipment Status
Equipment L51919 | Condition: Degraded performance | Action Required: Major overhaul recommended

5. Safety Concerns
Emergency stop button sticking - temporarily marked with warning tape.

6. Detailed Findings
During routine inspection of L51919, discovered severe wear on main drive chain causing product misalignment. The tensioner spring had completely failed, allowing excessive chain slack. This caused damage to three sprockets which were replaced. Additionally, found hydraulic cylinder seals leaking, resulting in insufficient clamping pressure. Replaced all hydraulic seals and refilled system. The root cause appears to be operation beyond recommended duty cycle. Machine running but at 70% capacity.

7. Conclusion
Machine requires comprehensive overhaul within 2 weeks to prevent total failure.
"""

report_L51800 = """
Company: Industrial Systems B.V.
Report Title: Facility Maintenance Report
Reporting Period: Week 44, 2024
Prepared by: Ahmed Hassan
Date: November 4, 2024

1. Overview
Corrective maintenance on assembly robot L51800 after reported accuracy issues.

2. Maintenance Summary
Task: Precision calibration L51800 | Date: Nov 2 | Completed by: Team C | Remarks: Cascading failures identified

3. Outstanding Issues
- Backup power supply showing battery warnings
- Software requires firmware update

4. Equipment Status
Equipment L51800 | Condition: Restored to specifications | Action Required: Software update pending

5. Safety Concerns
Light curtain sensor intermittent - additional physical barriers installed.

6. Detailed Findings
Robot L51800 was producing defective assemblies due to positioning errors. Investigation revealed worn linear bearings on X-axis causing 2mm deviation. The wear was accelerated by contaminated lubricant from a failed wiper seal. This misalignment damaged the gripper mechanism which required replacement. Additionally discovered the encoder cable was partially severed, causing intermittent position feedback loss. Replaced linear bearings, wiper seals, gripper assembly, and encoder cable. Root cause traced to inadequate environmental protection allowing coolant mist ingress.

7. Conclusion
Machine fully operational. Recommend installing additional environmental shields.
"""

# Verwerk alle reports
reports = {
    "L51364": report_L51364,
    "L51919": report_L51919,
    "L51800": report_L51800
}

all_results = []

for machine_id, report_text in reports.items():
    print(f"\nVerwerken: Machine {machine_id}")
    print("-" * 50)
    
    result = lx.extract(
        text_or_documents=report_text,
        prompt_description=prompt,
        examples=examples,
        model_id="gemini-2.5-flash",
    )
    
    all_results.append(result)
    
    # Print resultaten per machine
    defects = [e for e in result.extractions if e.extraction_class == "defect_part"]
    causes = [e for e in result.extractions if e.extraction_class == "root_cause"]
    replaced = [e for e in result.extractions if e.extraction_class == "replaced_part"]
    
    print(f"\nDefecte onderdelen ({len(defects)}):")
    for d in defects:
        print(f"  - {d.extraction_text}")
    
    print(f"\nOorzaken ({len(causes)}):")
    for c in causes:
        print(f"  - {c.extraction_text}")
    
    print(f"\nVervangen onderdelen ({len(replaced)}):")
    for r in replaced:
        print(f"  - {r.extraction_text}")

# Sla alle resultaten op
lx.io.save_annotated_documents(all_results, output_name="maintenance_analysis.jsonl", output_dir=".")

# Maak visualisatie
html_content = lx.visualize("maintenance_analysis.jsonl")
with open("maintenance_visualization.html", "w", encoding='utf-8') as f:
    if hasattr(html_content, 'data'):
        f.write(html_content.data)
    else:
        f.write(html_content)

print("\n✓ Klaar!")
print("✓ Resultaten: maintenance_analysis.jsonl")
print("✓ Visualisatie: maintenance_visualization.html")