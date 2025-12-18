# 💬 Dialogue Summarization AI

An interactive web application that transforms conversations into concise summaries using Google's FLAN-T5 model and advanced prompt engineering techniques.

## ✨ Features

- **Multiple Prompting Strategies**: Experiment with different zero-shot prompting techniques
- **Real-time Summarization**: Generate summaries instantly with adjustable parameters
- **Example Dialogues**: Pre-loaded examples from the DialogSum dataset
- **Interactive UI**: Modern, user-friendly interface built with Streamlit
- **Configurable Generation**: Adjust temperature and token length for different results

## 🚀 Live Demo

[View Live App](#) *(Link will be added after deployment)*

## 🛠️ Local Setup

### Prerequisites
- Python 3.8 or higher
- pip

### Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd Lab1_app
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the app:
```bash
streamlit run app.py
```

4. Open your browser and navigate to `http://localhost:8501`

## 📚 How It Works

This application demonstrates **prompt engineering** for dialogue summarization:

1. **Zero-Shot Direct**: Pass dialogue directly to the model
2. **Zero-Shot Instructed**: Explicitly instruct the model to summarize
3. **Zero-Shot Question**: Frame the task as a question

The app uses the **FLAN-T5-base** model, which is fine-tuned on various NLP tasks and excels at understanding instructions.

## 🎯 Use Cases

- **Customer Service**: Summarize support conversations
- **Meeting Notes**: Quick summaries of team discussions
- **Chat Analysis**: Extract key points from messaging threads
- **Research**: Analyze interview transcripts

## 🧰 Technologies

- **Streamlit**: Web framework
- **Hugging Face Transformers**: Model inference
- **PyTorch**: Deep learning backend
- **DialogSum Dataset**: Example dialogues

## 📖 Dataset

This app uses the [DialogSum dataset](https://huggingface.co/datasets/knkarthick/dialogsum) which contains:
- 12,460 training dialogues
- 1,500 test dialogues
- Real-world conversation scenarios

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Submit pull requests

## 📄 License

This project is based on Coursera course materials and is for educational purposes.

## 🙏 Acknowledgments

- Google for the FLAN-T5 model
- Hugging Face for the transformers library
- DialogSum dataset creators
