from pptx import Presentation
from pptx.util import Inches, Pt

def add_slide(prs, title, content, slide_layout=None):
    if slide_layout is None:
        slide_layout = prs.slide_layouts[1] # Title and Content
    slide = prs.slides.add_slide(slide_layout)
    title_shape = slide.shapes.title
    title_shape.text = title
    
    if content:
        body_shape = slide.shapes.placeholders[1]
        tf = body_shape.text_frame
        if isinstance(content, list):
            for idx, item in enumerate(content):
                p = tf.add_paragraph()
                p.text = item
                p.level = 0
                if idx == 0:
                    tf.text = item # First item replaces the default empty paragraph
                    p.text = "" # remove duplicate
        else:
            tf.text = content
    return slide

def main():
    prs = Presentation()

    # Slide 1: Title
    slide_layout_0 = prs.slide_layouts[0] # Title Slide
    slide_1 = prs.slides.add_slide(slide_layout_0)
    slide_1.shapes.title.text = "Sales Dashboard & Trend Analysis"
    slide_1.shapes.placeholders[1].text = "Data Science Internship Project"

    # Slide 2: Problem Statement
    add_slide(prs, "Problem Statement", "Businesses struggle to track sales trends and profitability across regions and categories in real time.")

    # Slide 3: Solution
    add_slide(prs, "Solution", "An interactive Python dashboard that visualizes sales KPIs, trends, and regional performance using real data.")

    # Slide 4: Tools & Technologies
    add_slide(prs, "Tools & Technologies", [
        "Python", "Pandas", "Matplotlib", "Seaborn", "Plotly", "Streamlit", "Jupyter"
    ])

    # Slide 5: Dataset Overview
    add_slide(prs, "Dataset Overview", [
        "Rows: 1000",
        "Key Columns: Order Date, Region, Category, Product, Sales, Profit, Discount, Quantity"
    ])

    # Slide 6: Architecture/Workflow
    add_slide(prs, "Architecture / Workflow", "Data Generation → Cleaning → EDA → Dashboard → Deployment")

    # Slide 7: EDA Insights
    add_slide(prs, "EDA Insights", [
        "Consistent sales growth observed towards the end of the year.",
        "Technology category generates the highest revenue but requires careful discount management.",
        "Certain regions underperform in profitability despite high sales volume."
    ])

    # Slide 8: Dashboard Demo
    slide_8 = add_slide(prs, "Dashboard Demo", "")
    try:
        slide_8.shapes.add_picture("visuals/screenshot_kpi.png", Inches(1), Inches(2), width=Inches(8))
    except Exception as e:
        print(f"Warning: Could not add image to slide 8. Ensure screenshot_kpi.png exists. {e}")

    # Slide 9: Workshop Structure
    add_slide(prs, "Workshop Structure", [
        "Target: Python beginners",
        "Duration: 4 hours",
        "Skills: Pandas EDA + Streamlit Dashboard"
    ])

    # Slide 10: Learning Outcomes
    add_slide(prs, "Learning Outcomes", [
        "Load & clean data",
        "Perform EDA",
        "Create visualizations",
        "Build interactive dashboard",
        "Deploy with Streamlit"
    ])

    prs.save("Sales_Dashboard_Presentation.pptx")
    print("Created Sales_Dashboard_Presentation.pptx")

if __name__ == "__main__":
    main()
