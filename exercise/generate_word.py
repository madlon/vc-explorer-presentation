from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = Document()

# Title
title = doc.add_heading('"Should We Sell or Hold?" – Venture Fund IRR and Carry Exercise', level=0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
title_run = title.runs[0]
title_run.font.color.rgb = RGBColor(255, 107, 53)  # Orange accent
title_run.font.size = Pt(18)

doc.add_paragraph()

# Background Section
doc.add_heading('Background', level=1)
background = doc.add_paragraph()
background.add_run(
    "You are managing a €50M early-stage venture fund with a 10-year life and an 8% hurdle rate. "
    "The fund has been active for 9 years and has already distributed €82M to Limited Partners (LPs) "
    "from successful exits. One portfolio company remains in the fund."
)
doc.add_paragraph()
background2 = doc.add_paragraph()
background2.add_run(
    "This company recently completed a Series D funding round at a €200M post-money valuation. "
    "Your fund owns 10% of the company, giving you a current Net Asset Value (NAV) of €20M "
    "for this remaining position."
)

doc.add_paragraph()

# Scenario 1
doc.add_heading('Scenario 1 – Baseline Fund IRR', level=1)
scenario1 = doc.add_paragraph()
scenario1.add_run(
    "Calculate the fund's current Internal Rate of Return (IRR) based on:"
)

bullets1 = [
    "Paid-in Capital (PIC): €50M invested over Years 1-3",
    "Distributions: €82M already returned to LPs over Years 4-9",
    "Current NAV: €20M from your 10% stake (not yet realized)"
]

for bullet in bullets1:
    p = doc.add_paragraph(bullet, style='List Bullet')
    p.paragraph_format.left_indent = Inches(0.5)

question1 = doc.add_paragraph()
question1.add_run("Questions:").bold = True
q_bullets1 = [
    "What is the fund's current IRR including unrealized NAV?",
    "Does this IRR exceed the 8% hurdle rate?",
    "Would GP carry be triggered at this point? If so, how much?"
]

for q in q_bullets1:
    p = doc.add_paragraph(q, style='List Bullet')
    p.paragraph_format.left_indent = Inches(0.75)

doc.add_paragraph()

# Scenario 2
doc.add_heading('Scenario 2 – Secondary Exit Opportunity', level=1)
scenario2 = doc.add_paragraph()
scenario2.add_run(
    "A secondary buyer has approached you with an offer to acquire your 10% stake today. "
    "They are offering to purchase at a 40% discount to the Series D valuation. "
    "This would result in a €12M cash exit (€20M × 60% = €12M)."
)

doc.add_paragraph()

question2 = doc.add_paragraph()
question2.add_run("Tasks:").bold = True
q_bullets2 = [
    "Recalculate the fund's IRR if you accept the secondary sale offer",
    "Determine if the IRR exceeds the 8% hurdle rate",
    "Calculate GP carry (20% of profits above the hurdle)",
    "Compare this outcome to the baseline scenario"
]

for q in q_bullets2:
    p = doc.add_paragraph(q, style='List Bullet')
    p.paragraph_format.left_indent = Inches(0.75)

doc.add_paragraph()

# Scenario 3
doc.add_heading('Scenario 3 – Hold for IPO', level=1)
scenario3 = doc.add_paragraph()
scenario3.add_run(
    "The company's management team is optimistic about going public via an Initial Public Offering (IPO) "
    "in 3 years (Year 12 of the fund). You need to evaluate this scenario under different IPO valuation outcomes."
)

doc.add_paragraph()

question3 = doc.add_paragraph()
question3.add_run("Calculate IRR and GP carry for each IPO scenario:").bold = True
q_bullets3 = [
    "IPO Valuation: €220M (modest outcome, 10% growth from Series D)",
    "IPO Valuation: €250M (moderate outcome, 25% growth from Series D)",
    "IPO Valuation: €300M (strong outcome, 50% growth from Series D)"
]

for q in q_bullets3:
    p = doc.add_paragraph(q, style='List Bullet')
    p.paragraph_format.left_indent = Inches(0.75)

doc.add_paragraph()

backsolve = doc.add_paragraph()
backsolve.add_run("Backsolve Challenge:").bold = True
backsolve.add_run(
    " What is the minimum IPO valuation required in Year 12 to achieve the same IRR "
    "as accepting the secondary sale today? Use Excel's Goal Seek or Solver to find this value."
)

doc.add_paragraph()

# Discussion Questions
doc.add_heading('Discussion Questions', level=1)
discussion_intro = doc.add_paragraph()
discussion_intro.add_run(
    "After completing all calculations, consider the following strategic questions:"
)

discussion_qs = [
    "Should you accept the secondary offer or wait for the IPO? What factors influence your decision?",
    "How do timing and potential upside affect the fund's IRR and GP carry?",
    "How sensitive is the fund's performance to exit timing at this late stage?",
    "What risks does each path present? (e.g., market conditions, company execution, dilution)",
    "If you were an LP in this fund, which option would you prefer and why?",
    "How does the hurdle rate mechanism affect the GP's incentives in this decision?"
]

for q in discussion_qs:
    p = doc.add_paragraph(q, style='List Bullet')
    p.paragraph_format.left_indent = Inches(0.5)

doc.add_paragraph()
doc.add_paragraph()

# Instructions footer
footer_heading = doc.add_heading('Instructions', level=1)
instructions = doc.add_paragraph()
instructions.add_run(
    "Use the accompanying Excel file (vc_fund_exercise.xlsx) to perform all calculations. "
    "The workbook contains three sheets:"
)

sheet_list = [
    "Cash Flows: Year-by-year breakdown of capital calls and distributions",
    "Inputs: All fund parameters and scenario assumptions (editable)",
    "Calculations: IRR calculations for each scenario with formulas",
    "Comparison: Side-by-side comparison of all exit scenarios"
]

for item in sheet_list:
    p = doc.add_paragraph(item, style='List Bullet')
    p.paragraph_format.left_indent = Inches(0.5)

doc.add_paragraph()

final_note = doc.add_paragraph()
final_note.add_run("Tip: ").bold = True
final_note.add_run(
    "Pay close attention to the timing of cash flows. IRR is highly sensitive to both "
    "the magnitude and timing of returns. An earlier exit at a lower value may sometimes "
    "yield a higher IRR than a later exit at a higher value."
)

# Save document
doc.save('/Users/madslontoft/Documents/GitHub/EUF-pilot/exercise/vc_fund_exercise_description.docx')
print("✓ Word document created: vc_fund_exercise_description.docx")
