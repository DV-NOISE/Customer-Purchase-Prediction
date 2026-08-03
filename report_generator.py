from docx import Document
from docx.shared import Inches, Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
import os
from datetime import datetime


def set_cell_shading(cell, color_hex):
    shading = cell._element.get_or_add_tcPr()
    shd = shading.makeelement(qn('w:shd'), {
        qn('w:fill'): color_hex,
        qn('w:val'): 'clear'
    })
    shading.append(shd)


def add_formatted_table(doc, headers, rows, col_widths=None):
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.style = 'Table Grid'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER

    header_row = table.rows[0]
    for i, header in enumerate(headers):
        cell = header_row.cells[i]
        cell.text = header
        set_cell_shading(cell, '1E3C78')
        for paragraph in cell.paragraphs:
            paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for run in paragraph.runs:
                run.font.color.rgb = RGBColor(255, 255, 255)
                run.font.bold = True
                run.font.size = Pt(10)

    for row_idx, row_data in enumerate(rows):
        row = table.rows[row_idx + 1]
        for col_idx, value in enumerate(row_data):
            cell = row.cells[col_idx]
            cell.text = str(value)
            for paragraph in cell.paragraphs:
                paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
                for run in paragraph.runs:
                    run.font.size = Pt(10)

    return table


def add_image_with_caption(doc, image_path, caption, width=Inches(5.5)):
    if os.path.exists(image_path):
        doc.add_picture(image_path, width=width)
        last_para = doc.paragraphs[-1]
        last_para.alignment = WD_ALIGN_PARAGRAPH.CENTER

        cap = doc.add_paragraph(caption)
        cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        cap.runs[0].italic = True
        cap.runs[0].font.size = Pt(9)
        cap.runs[0].font.color.rgb = RGBColor(100, 100, 100)


def generate_report(df, model_results, feature_names):
    doc = Document()

    style = doc.styles['Normal']
    font = style.font
    font.name = 'Times New Roman'
    font.size = Pt(12)

    for _ in range(6):
        doc.add_paragraph()

    title = doc.add_heading('Customer Purchase Prediction', level=0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER

    subtitle = doc.add_paragraph()
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = subtitle.add_run('Predicting Online Shopping Purchase Intentions Using Machine Learning')
    run.font.size = Pt(14)
    run.font.color.rgb = RGBColor(80, 80, 80)

    for _ in range(3):
        doc.add_paragraph()

    info_para = doc.add_paragraph()
    info_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = info_para.add_run('Project Report')
    run.font.size = Pt(13)
    run.bold = True

    date_para = doc.add_paragraph()
    date_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = date_para.add_run(f'Date: {datetime.now().strftime("%B %d, %Y")}')
    run.font.size = Pt(12)

    for _ in range(4):
        doc.add_paragraph()

    dept = doc.add_paragraph()
    dept.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = dept.add_run('Department of Computer Science')
    run.italic = True
    run.font.color.rgb = RGBColor(100, 100, 100)

    doc.add_page_break()

    doc.add_heading('Table of Contents', level=1)
    toc_items = [
        '1. Abstract',
        '2. Introduction',
        '3. Literature Review',
        '4. Dataset Description',
        '5. System Architecture',
        '6. Methodology',
        '7. Results and Analysis',
        '8. Conclusion and Future Work',
        '9. References',
    ]
    for item in toc_items:
        p = doc.add_paragraph(item)
        p.paragraph_format.space_after = Pt(4)

    doc.add_page_break()

    doc.add_heading('1. Abstract', level=1)
    doc.add_paragraph(
        'Online retailers invest significant resources in understanding visitor behavior '
        'to improve conversion rates. This project presents a machine learning based system '
        'for predicting whether a visitor to an online shopping platform will complete a '
        'purchase during their browsing session. We utilized the Online Shoppers Purchasing '
        'Intention dataset from the UCI Machine Learning Repository, which contains 12,330 '
        'browsing sessions characterized by page visit metrics, temporal features, and user '
        'attributes. Six engineered interaction features were derived to capture session '
        'engagement patterns. Four classification algorithms were trained and evaluated: '
        'Logistic Regression, Random Forest, XGBoost, and Support Vector Machine. The models '
        'were assessed using accuracy, F1 score, and AUC ROC metrics, with class balancing '
        'techniques applied to address the inherent skew in the target variable where only '
        'about 15% of sessions result in a purchase.'
    )

    doc.add_page_break()

    doc.add_heading('2. Introduction', level=1)
    doc.add_heading('2.1 Problem Statement', level=2)
    doc.add_paragraph(
        'E commerce platforms handle millions of browsing sessions daily, yet only a small '
        'fraction of these sessions result in actual purchases. Understanding which sessions '
        'are likely to convert is critical for implementing targeted interventions such as '
        'personalized offers, real time chat support, or retargeting campaigns. The challenge '
        'lies in accurately identifying purchase intent from browsing behavior signals in '
        'real time, given the imbalanced nature of conversion data.'
    )

    doc.add_heading('2.2 Motivation', level=2)
    doc.add_paragraph(
        'According to Baymard Institute research, the average cart abandonment rate across '
        'e commerce platforms exceeds 69%. Even a modest improvement in identifying high intent '
        'sessions can translate to substantial revenue gains. Predictive models that flag '
        'likely purchasers enable proactive engagement strategies, while identifying at risk '
        'sessions allows for timely intervention through incentives or support.'
    )

    doc.add_heading('2.3 Objectives', level=2)
    doc.add_paragraph(
        'The primary objectives of this project are: (a) to analyze the Online Shoppers '
        'Purchasing Intention dataset and extract meaningful patterns from browsing behavior, '
        '(b) to engineer additional features that capture session engagement and page '
        'interaction intensity, (c) to train and compare multiple machine learning classifiers '
        'for purchase prediction with appropriate handling of class imbalance, and (d) to '
        'provide a deployable model that can serve predictions through a REST API.'
    )

    doc.add_page_break()

    doc.add_heading('3. Literature Review', level=1)
    doc.add_paragraph(
        'Purchase intention prediction has been an active area of research in both academia '
        'and industry. Early work focused on demographic based customer segmentation and '
        'rule based approaches derived from marketing theory.'
    )

    doc.add_heading('3.1 Behavioral Analytics in E Commerce', level=2)
    doc.add_paragraph(
        'Clickstream analysis emerged as a powerful approach in the early 2000s, with '
        'researchers demonstrating that page visit patterns, session duration, and navigation '
        'paths could predict purchase outcomes. Moe and Fader (2004) developed a model of '
        'online purchasing behavior using clickstream data, showing that browsing patterns '
        'differ systematically between buyers and non buyers. The concept of page value, '
        'later formalized by Google Analytics, quantifies the contribution of individual '
        'pages to conversion events.'
    )

    doc.add_heading('3.2 Machine Learning Approaches', level=2)
    doc.add_paragraph(
        'The application of machine learning to purchase prediction gained momentum with '
        'the availability of large scale browsing datasets. Sakar et al. (2019), who created '
        'the dataset used in this project, demonstrated that ensemble methods such as Random '
        'Forest and Gradient Boosting consistently outperform single classifiers on this task. '
        'Chen and Guestrin (2016) introduced XGBoost, which has since become a standard tool '
        'for tabular prediction tasks due to its regularization capabilities and handling of '
        'missing values.'
    )

    doc.add_heading('3.3 Handling Class Imbalance', level=2)
    doc.add_paragraph(
        'Purchase prediction datasets typically exhibit significant class imbalance, with '
        'conversion rates ranging from 2% to 20%. Techniques such as SMOTE (Chawla et al., '
        '2002), cost sensitive learning through class weights, and threshold optimization '
        'have been shown to improve model performance on the minority class. In our work, '
        'we employ class weight balancing across all four classifiers to ensure the models '
        'do not trivially predict the majority class.'
    )

    doc.add_page_break()

    doc.add_heading('4. Dataset Description', level=1)
    doc.add_paragraph(
        'We used the Online Shoppers Purchasing Intention dataset originally published by '
        'Sakar et al. (2019) and hosted on both the UCI Machine Learning Repository and '
        'Kaggle. The dataset contains 12,330 browsing sessions collected from an online '
        'retail website over a one year period. Each record represents a unique session '
        'from a distinct user.'
    )

    doc.add_heading('4.1 Feature Overview', level=2)
    doc.add_paragraph(
        'The dataset consists of 10 numerical and 8 categorical attributes. The numerical '
        'features capture page visit counts and durations across three page categories '
        '(Administrative, Informational, and Product Related), along with Google Analytics '
        'metrics such as Bounce Rate, Exit Rate, and Page Value. Categorical features include '
        'the month of the session, operating system, browser type, geographic region, traffic '
        'source, visitor type, and whether the session occurred on a weekend.'
    )

    doc.add_heading('4.2 Target Variable', level=2)

    total = len(df) if df is not None else 12330
    pos = int(df['Revenue'].sum()) if df is not None and 'Revenue' in df.columns else 1908
    neg = total - pos
    doc.add_paragraph(
        f'The target variable "Revenue" is binary, indicating whether a session resulted '
        f'in a transaction. In our dataset, {pos} sessions ({pos/total*100:.1f}%) resulted '
        f'in a purchase while {neg} sessions ({neg/total*100:.1f}%) did not, reflecting the '
        f'typical class imbalance encountered in e commerce conversion prediction.'
    )

    doc.add_heading('4.3 Exploratory Data Analysis', level=2)
    doc.add_paragraph(
        'We conducted a thorough exploratory analysis to understand the data distributions '
        'and relationships between features and the target variable. Key findings are '
        'presented in the following visualizations.'
    )

    add_image_with_caption(doc, 'plots/revenue_distribution.png',
                           'Figure 1: Distribution of purchase vs non purchase sessions')
    add_image_with_caption(doc, 'plots/monthly_sessions.png',
                           'Figure 2: Monthly session volume colored by purchase outcome')
    add_image_with_caption(doc, 'plots/pagevalues_by_revenue.png',
                           'Figure 3: Page values distribution by purchase outcome')
    add_image_with_caption(doc, 'plots/bounce_vs_exit.png',
                           'Figure 4: Bounce rate vs exit rate scatter plot')

    doc.add_page_break()

    doc.add_heading('5. System Architecture', level=1)
    doc.add_paragraph(
        'Our system follows a modular pipeline architecture with clearly separated stages '
        'for data ingestion, preprocessing, feature engineering, model training, and '
        'evaluation. Each stage is implemented as an independent Python module, facilitating '
        'maintenance and iterative improvement.'
    )

    doc.add_heading('5.1 Pipeline Stages', level=2)
    doc.add_paragraph(
        'The pipeline begins with data acquisition from Kaggle using the kagglehub library. '
        'The preprocessing module handles missing values, encodes categorical variables, '
        'and converts boolean fields to numeric format. The feature engineering module then '
        'constructs six additional interaction features capturing session engagement intensity. '
        'These features are fed into the model training module, which trains four classifiers '
        'with appropriate class balancing and performs hyperparameter tuning via grid search. '
        'Finally, the evaluation module computes performance metrics and generates comparative '
        'visualizations.'
    )

    doc.add_heading('5.2 Technology Stack', level=2)
    doc.add_paragraph(
        'The backend system is built in Python, leveraging pandas and numpy for data manipulation, '
        'scikit-learn for preprocessing and classical ML models, XGBoost for gradient boosting, '
        'matplotlib and seaborn for visualization, and Flask for model serving. The kagglehub '
        'library handles dataset acquisition from Kaggle.'
    )
    doc.add_paragraph(
        'The frontend is a custom-built interactive web application utilizing HTML, JavaScript, '
        'and CSS. It features a modern, responsive design with glassmorphism aesthetics and '
        'provides users with real-time prediction feedback via an animated probability gauge '
        'as they adjust session parameters.'
    )

    doc.add_page_break()

    doc.add_heading('6. Methodology', level=1)

    doc.add_heading('6.1 Feature Engineering', level=2)
    doc.add_paragraph(
        'Beyond the 17 original features in the dataset, we engineered 6 additional interaction '
        'features designed to capture session engagement patterns more effectively.'
    )

    eng_features = [
        ['product_page_value', 'ProductRelated x PageValues', 'Captures product browsing weighted by page contribution to revenue'],
        ['total_pages', 'Sum of all page type visits', 'Overall session breadth'],
        ['total_duration', 'Sum of all page durations', 'Total time spent in the session'],
        ['bounce_exit_ratio', 'BounceRate / (BounceRate + ExitRate)', 'Relative bounce tendency vs exit tendency'],
        ['page_value_per_product', 'PageValues / ProductRelated', 'Revenue contribution per product page viewed'],
        ['duration_per_page', 'total_duration / total_pages', 'Average time spent per page visit'],
    ]

    add_formatted_table(doc,
                        ['Feature', 'Formula', 'Interpretation'],
                        eng_features)
    doc.add_paragraph()

    doc.add_heading('6.2 Classification Models', level=2)
    doc.add_paragraph(
        'We trained four classification algorithms, each with class balancing to address the '
        'skewed target distribution.'
    )
    doc.add_paragraph(
        'Logistic Regression was used as the baseline with class_weight set to "balanced". '
        'Random Forest was configured with 200 trees, maximum depth of 15, and balanced class '
        'weights. XGBoost used gradient boosting with scale_pos_weight computed from the class '
        'ratio to upweight the minority class. SVM with an RBF kernel and balanced weights '
        'was trained on standardized features.'
    )

    doc.add_heading('6.3 Hyperparameter Tuning', level=2)
    doc.add_paragraph(
        'Grid search with 3 fold cross validation was applied to the Random Forest model, '
        'exploring combinations of tree count (100, 200, 300), maximum depth (10, 15, 20), '
        'and minimum samples per split (2, 5, 10). The F1 score served as the optimization '
        'metric to balance precision and recall on the minority class.'
    )

    doc.add_heading('6.4 Data Splitting', level=2)
    doc.add_paragraph(
        'The dataset was split into 80% training and 20% test sets using stratified sampling '
        'to preserve the target class ratio. Logistic Regression and SVM were trained on '
        'standardized features (zero mean, unit variance), while tree based models were '
        'trained on the original feature scale.'
    )

    doc.add_page_break()

    doc.add_heading('7. Results and Analysis', level=1)

    doc.add_heading('7.1 Model Performance Summary', level=2)
    doc.add_paragraph(
        'All models were evaluated on the held out test set. The following table summarizes '
        'the key metrics.'
    )

    perf_rows = []
    for name in model_results:
        r = model_results[name]
        perf_rows.append([
            name,
            f"{r['accuracy']:.4f}",
            f"{r['f1_score']:.4f}",
            f"{r['auc']:.4f}"
        ])

    add_formatted_table(doc,
                        ['Model', 'Accuracy', 'F1 Score', 'AUC ROC'],
                        perf_rows)
    doc.add_paragraph()

    doc.add_heading('7.2 Confusion Matrices', level=2)
    doc.add_paragraph(
        'The confusion matrices below show the distribution of correct and incorrect '
        'predictions for each model on the test set.'
    )
    add_image_with_caption(doc, 'plots/confusion_matrices.png',
                           'Figure 5: Confusion matrices for all trained models',
                           width=Inches(6))

    doc.add_heading('7.3 ROC Curve Analysis', level=2)
    doc.add_paragraph(
        'The ROC curves plot the true positive rate against the false positive rate at '
        'various classification thresholds. Higher AUC values indicate better overall '
        'discrimination between purchasers and non purchasers.'
    )
    add_image_with_caption(doc, 'plots/roc_curves.png',
                           'Figure 6: ROC curves comparing all models',
                           width=Inches(5))

    doc.add_heading('7.4 Feature Importance', level=2)
    doc.add_paragraph(
        'The feature importance analysis from the best performing tree model reveals which '
        'session attributes are most predictive of purchase behavior.'
    )
    add_image_with_caption(doc, 'plots/feature_importance.png',
                           'Figure 7: Feature importance from the best tree model',
                           width=Inches(5))

    doc.add_heading('7.5 Model Comparison', level=2)
    add_image_with_caption(doc, 'plots/model_comparison.png',
                           'Figure 8: Side by side comparison of model metrics',
                           width=Inches(5.5))

    doc.add_page_break()

    doc.add_heading('8. Conclusion and Future Work', level=1)

    doc.add_heading('8.1 Summary', level=2)
    doc.add_paragraph(
        'This project successfully demonstrated the application of machine learning for '
        'predicting online purchase intentions using real world browsing session data from '
        'Kaggle. We built an end to end pipeline covering data acquisition, preprocessing, '
        'feature engineering, model training with class balancing, and comprehensive evaluation. '
        'The engineered interaction features, particularly product page value and duration '
        'per page, contributed meaningfully to model performance.'
    )

    doc.add_heading('8.2 Limitations', level=2)
    doc.add_paragraph(
        'The dataset captures a snapshot from a single online retailer, which limits '
        'generalizability to other platforms and product categories. The feature set does '
        'not include user level purchase history or product catalog information, which '
        'could enhance prediction accuracy. Additionally, the temporal ordering of sessions '
        'is not fully exploited; sequential models could potentially capture browsing pattern '
        'evolution over time.'
    )

    doc.add_heading('8.3 Future Directions', level=2)
    doc.add_paragraph(
        'Several directions exist for extending this work. Deep learning models such as '
        'LSTMs could model the sequential nature of page visits within a session. '
        'Incorporating product level features and user browsing history would enable '
        'more personalized predictions. Real time deployment with streaming data '
        'processing would allow for immediate intervention during active sessions. '
        'Finally, A/B testing the model driven interventions against baseline strategies '
        'would quantify the actual business impact of the prediction system.'
    )

    doc.add_page_break()

    doc.add_heading('9. References', level=1)

    references = [
        'C.O. Sakar, S.O. Polat, M. Katircioglu, Y. Kastro, "Real time prediction of '
        'online shoppers purchasing intention using multilayer perceptron and LSTM recurrent '
        'neural networks," Neural Computing and Applications, vol. 31, pp. 6893 to 6908, 2019.',

        'T. Chen and C. Guestrin, "XGBoost: A Scalable Tree Boosting System," Proceedings '
        'of the 22nd ACM SIGKDD International Conference on Knowledge Discovery and Data '
        'Mining, pp. 785 to 794, 2016.',

        'L. Breiman, "Random Forests," Machine Learning, vol. 45, no. 1, pp. 5 to 32, 2001.',

        'F. Pedregosa et al., "Scikit learn: Machine Learning in Python," Journal of Machine '
        'Learning Research, vol. 12, pp. 2825 to 2830, 2011.',

        'N.V. Chawla, K.W. Bowyer, L.O. Hall, W.P. Kegelmeyer, "SMOTE: Synthetic Minority '
        'Over sampling Technique," Journal of Artificial Intelligence Research, vol. 16, '
        'pp. 321 to 357, 2002.',

        'W.W. Moe and P.S. Fader, "Dynamic Conversion Behavior at E Commerce Sites," '
        'Management Science, vol. 50, no. 3, pp. 326 to 335, 2004.',

        'A. Geron, "Hands On Machine Learning with Scikit Learn, Keras, and TensorFlow," '
        "O'Reilly Media, 2nd Edition, 2019.",

        'W. McKinney, "Data Structures for Statistical Computing in Python," Proceedings '
        'of the 9th Python in Science Conference, pp. 56 to 61, 2010.',

        'Baymard Institute, "Cart Abandonment Rate Statistics," 2023. '
        'Available: https://baymard.com/lists/cart-abandonment-rate',

        'UCI Machine Learning Repository, "Online Shoppers Purchasing Intention Dataset," '
        '2018. Available: https://archive.ics.uci.edu/ml/datasets/Online+Shoppers+Purchasing+Intention+Dataset',
    ]

    for i, ref in enumerate(references, 1):
        p = doc.add_paragraph(f'[{i}] {ref}')
        p.paragraph_format.space_after = Pt(6)
        for run in p.runs:
            run.font.size = Pt(10)

    output_path = 'Project_Report.docx'
    doc.save(output_path)
    print(f"  Project report saved to {output_path}")
    return output_path
