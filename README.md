# 🎓 Student Placement Prediction System

A beginner-friendly Machine Learning classification project that predicts whether a student is likely to be **Placed** or **Not Placed** based on academic performance, skills, internships, projects, and aptitude scores.

## 📌 Project Overview

The Student Placement Prediction System uses Machine Learning to analyze student information and predict placement status.

This project uses the **Random Forest Classification** algorithm to train a model using student-related data.

The main objective is to understand how Machine Learning classification works in a real-world educational example.

## 🎯 Project Objectives

- Predict student placement status.
- Understand Machine Learning classification.
- Analyze student academic performance.
- Identify important factors affecting model predictions.
- Evaluate model performance using classification metrics.
- Save the trained Machine Learning model for future use.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming Language |
| Pandas | Data Handling |
| Matplotlib | Data Visualization |
| Seaborn | Statistical Visualization |
| Scikit-learn | Machine Learning |
| Joblib | Saving the Trained Model |

## 📂 Project Structure

```text
Student-Placement-Prediction/
│
├── student_placement.csv
├── placement_prediction.py
├── placement_model.pkl
├── README.md
│
└── requirements.txt
```

## 📊 Dataset Description

The dataset contains student academic and skill-related information.

| Column Name | Description |
|---|---|
| CGPA | Student CGPA |
| Tenth_Percentage | 10th Standard Percentage |
| Twelfth_Percentage | 12th Standard Percentage |
| Internships | Number of Internships |
| Projects | Number of Projects |
| Communication_Skills | Communication Skills Score |
| Aptitude_Score | Aptitude Test Score |
| Technical_Skills | Technical Skills Score |
| Placement_Status | Target variable (Placed / Not Placed) |

**Note:** The supplied CSV dataset is synthetic teaching data. It does not represent real student placement records.

## 🤖 Machine Learning Algorithm

**Random Forest Classifier**

Random Forest is a supervised Machine Learning algorithm used for classification and prediction.

In this project, it predicts two possible outcomes:

- Placed
- Not Placed

### Model Configuration

- Number of Estimators: 100
- Random State: 42
- Class Weight: Balanced
- Training Data: 80%
- Testing Data: 20%

## ⚙️ Project Workflow

1. Import required Python libraries.
2. Load the student placement dataset.
3. Check dataset information and missing values.
4. Separate input features (X) and target variable (y).
5. Split the dataset into training and testing data.
6. Create the Random Forest Classification model.
7. Train the Machine Learning model.
8. Predict placement status.
9. Evaluate model performance.
10. Visualize the confusion matrix and feature importance.
11. Save the trained model using Joblib.
12. Predict placement status for a new student.

## 📈 Model Evaluation

The model performance is evaluated using:

- Accuracy Score
- Precision
- Recall
- F1-Score
- Confusion Matrix

### Visualizations

**1. Confusion Matrix**

Displays the comparison between actual and predicted placement results.

**2. Feature Importance**

Shows which input features contribute most to the trained Random Forest model's predictions.

## 💻 Installation and Setup

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Open the Project Folder

```bash
cd Student-Placement-Prediction
```

### Step 3: Create a Virtual Environment (Optional)

```bash
python -m venv myenv
```

Activate the environment on Windows:

```bash
myenv\Scripts\activate
```

### Step 4: Install Required Libraries

```bash
pip install -r requirements.txt
```

Alternatively:

```bash
pip install pandas matplotlib seaborn scikit-learn joblib
```

### Step 5: Run the Project

```bash
python placement_prediction.py
```

## 🧪 Sample Student Prediction

The project predicts placement status for a new student using the following example:

| Feature | Value |
|---|---:|
| CGPA | 8.5 |
| 10th Percentage | 85 |
| 12th Percentage | 82 |
| Internships | 1 |
| Projects | 3 |
| Communication Skills | 8 |
| Aptitude Score | 80 |
| Technical Skills | 8 |

The model displays:

- Predicted Placement Status
- Estimated Probability of Being Placed

**Note:** The prediction probability is a model estimate, not a guarantee of actual placement.

## 🚀 Future Enhancements

- Develop a web application using Flask or Streamlit.
- Create an interactive student dashboard.
- Allow users to enter student details through a web form.
- Add more student performance features.
- Compare multiple classification algorithms.
- Improve model evaluation using cross-validation.

## ⚠️ Disclaimer

This project is developed for educational and learning purposes only.

The supplied dataset contains synthetic teaching data, not real student placement records. Predictions and model probabilities should not be used for actual hiring, admission, or placement decisions.

## 👩‍💻 Author

**Kaveri Thalkar**

B.Tech Computer Science & Engineering Student

**Project:** Student Placement Prediction System

**Technologies:** Python | Machine Learning | Random Forest | Scikit-learn

---

⭐ If you find this project useful, consider giving the repository a star on GitHub!

