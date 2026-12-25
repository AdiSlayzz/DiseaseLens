
# 🩺 DiseaseLens – AI X-ray Assistant

**An AI-powered educational application for chest X-ray classification and health-related information.**

DiseaseLens is a Class 12 Artificial Intelligence Capstone Project developed using Python and Streamlit. It combines an interactive chatbot with an AI-based chest X-ray classification system to demonstrate how Artificial Intelligence can be applied in healthcare.
# Deployed Link....-diseaselens ∙ main ∙ app.py



## 🚀 Project Overview

DiseaseLens is designed to help users explore basic information about chest X-rays and understand how an AI image classification model works.

The application uses a Vision Transformer (ViT) model to classify uploaded chest X-ray images into two categories:

- **NORMAL**
- **PNEUMONIA**

It also includes an interactive chatbot that answers questions related to the project, pneumonia, chest X-rays, and the technologies used.

## ✨ Features

### 1. 💬 AI Project Chatbot
- Interactive question-and-answer interface.
- Provides information about DiseaseLens.
- Answers questions about pneumonia and chest X-rays.
- Explains AI classification and the project workflow.
- Provides information about the technologies used.

### 2. 🩻 Chest X-ray Analysis
- Upload chest X-ray images.
- AI-powered image classification.
- Predicts Normal or Pneumonia.
- Displays model confidence scores for both classes.
- Provides a downloadable prediction report.

### 3. 📚 About the Project
- Project objectives and overview.
- Explanation of the AI workflow.
- Technologies and tools used.
- Discussion of project limitations.

## 🧠 AI Model

DiseaseLens uses the **NeuronZero/CXR-Classifier** model available on Hugging Face.

- **Architecture:** Vision Transformer (ViT)
- **Task:** Image Classification
- **Input:** Chest X-ray images
- **Output classes:** Normal and Pneumonia

The model processes the uploaded image and generates classification scores for the supported categories.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | Web application framework |
| PyTorch | Deep learning framework |
| Hugging Face Transformers | Pre-trained AI model |
| Pillow (PIL) | Image processing |
| Regular Expressions | Chatbot response matching |

## ⚙️ Installation and Setup

To run DiseaseLens locally:

**1. Clone the repository**

```bash
git clone https://github.com/adityavardhan3009/DiseaseLens.git
```

**2. Navigate to the project directory**

```bash
cd DiseaseLens
```

**3. Create a virtual environment**

```bash
python -m venv .venv
```

**4. Activate the virtual environment (Windows PowerShell)**

```powershell
.\.venv\Scripts\Activate.ps1
```

**5. Install the required packages**

```bash
pip install -r requirements.txt
```

**6. Run the application**

```bash
streamlit run app.py
```

The application will open in your web browser.

 ## 🌐 Live Application

<https://diseaselens-ai.streamlit.app/>

🚀 **[Launch DiseaseLens](https://diseaselens-ai.streamlit.app/)**

Try the live DiseaseLens chatbot and chest X-ray classification application.
## 📁 Project Structure

```text
DiseaseLens/
│
├── app.py              # Main Streamlit application
├── requirements.txt    # Required Python packages
└── README.md           # Project documentation
```

## ⚠️ Limitations and Disclaimer

- DiseaseLens is an educational prototype developed for an academic project.
- It is not a clinically validated medical diagnostic system.
- Predictions may be incorrect, even when the displayed confidence score is high.
- The model supports only Normal and Pneumonia classifications.
- It is not designed to detect fractures or other medical conditions.
- Model predictions must not be used for medical diagnosis, screening, treatment, or clinical decisions.

**Always consult a qualified healthcare professional for medical concerns.**

## 🎯 Project Objective

The main objective of DiseaseLens is to demonstrate the practical application of Artificial Intelligence, computer vision, and deep learning in healthcare-related image classification.

The project also aims to make AI concepts easier to understand through an interactive and user-friendly web application.

## 👨‍💻 Developer

**Developed as a Class 12 Artificial Intelligence Capstone Project.**

GitHub: [@adityavardhan3009](https://github.com/adityavardhan3009)

---

⭐ If you find this project interesting, consider giving the repository a star!

**DiseaseLens – Exploring AI in Healthcare.**
