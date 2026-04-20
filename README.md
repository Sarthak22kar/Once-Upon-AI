# 📖 Kids Story Generator AI ✨

An interactive, production-ready Streamlit web app that generates short, engaging, age-appropriate children's stories with clear moral lessons using AI.

## 🎯 Features

- **AI-Powered Story Generation** using Google's FLAN-T5 model from Hugging Face
- **Age-Appropriate Content** for 3-5, 6-8, and 9-12 year olds
- **Multiple Themes**: Animals, Space, Friendship, Magic, Adventure
- **Moral Lessons**: Kindness, Honesty, Sharing, Courage, Hard Work
- **Customizable Tone**: Funny, Adventurous, or Calm
- **Adjustable Length**: 50-200 words
- **Beautiful UI**: Soft pastel colors, rounded containers, kid-friendly design

## 🚀 Quick Start

### Local Installation

1. Clone or download this repository
2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the app:
```bash
streamlit run app.py
```

4. Open your browser to `http://localhost:8501`

## 🌐 Deploy to Hugging Face Spaces

1. Create a new Space on [Hugging Face](https://huggingface.co/spaces)
2. Select **Streamlit** as the SDK
3. Upload `app.py` and `requirements.txt`
4. Your app will be live in minutes!

## 🎨 UI/UX Highlights

- Gradient pastel background (light blue, lavender, soft yellow)
- Custom Google Font (Nunito)
- Glassmorphism effects
- Smooth animations and hover effects
- Emoji-rich interface
- Responsive centered layout
- Professional story cards with highlighted morals

## 🧠 Technical Details

- **Model**: `google/flan-t5-base` (text2text-generation)
- **Framework**: Streamlit + Hugging Face Transformers
- **Performance**: Model cached with `@st.cache_resource` for fast loading
- **Inference Only**: No training required
- **Dynamic Prompting**: Constructs prompts based on user inputs

## 📦 Dependencies

- `streamlit` - Web app framework
- `transformers` - Hugging Face model library
- `torch` - PyTorch backend
- `sentencepiece` - Tokenizer support

## 🎯 Usage

1. Select age group, theme, moral lesson, and tone
2. Adjust story length with the slider
3. Click "🚀 Generate Story"
4. Read the generated story with its moral lesson
5. Click "🔁 Regenerate" for a new story with the same settings

## 💡 Tips

- Shorter stories (50-100 words) work best for younger children
- Try different tones to see how the story style changes
- The "Regenerate" button creates a new story with the same parameters

## ❤️ Credits

Made with love using Hugging Face and Streamlit
