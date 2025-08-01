# Supplier Diversity Chatbot

**AI-Powered Assistant for Small Business Procurement Analysis**

## 🎯 Overview

An intelligent chatbot designed to help analyze and optimize supplier diversity initiatives, specifically focused on achieving small business procurement targets. This chatbot provides insights, recommendations, and interactive analysis for procurement data.

## 🚀 Features

- **Procurement Analysis**: Analyze Purchase Order (PO) data and small business percentages
- **Target Tracking**: Monitor progress toward procurement diversity goals (e.g., 25% small business target)
- **Gap Analysis**: Identify specific opportunities to increase small business participation
- **Supplier Recommendations**: AI-powered suggestions for supplier transitions
- **Interactive Dashboard**: Real-time data visualization and insights

## 🛠️ Technology Stack

- **Backend**: Python, FastAPI/Flask
- **AI/ML**: OpenAI GPT, LangChain, Vector databases
- **Data Processing**: Pandas, NumPy, Scikit-learn
- **Frontend**: Streamlit, React (optional)
- **Database**: PostgreSQL, ChromaDB/Pinecone for vector storage

## 📊 Use Cases

1. **Procurement Officers**: Track small business participation rates
2. **Diversity Managers**: Analyze supplier diversity metrics
3. **Executive Leadership**: Monitor compliance with diversity targets
4. **Procurement Teams**: Get recommendations for supplier transitions

## 🏗️ Project Structure

```
supplier-diversity-chatbot/
├── src/
│   ├── chatbot/           # Core chatbot logic
│   ├── data/              # Data processing modules
│   ├── models/            # AI/ML models
│   └── api/               # API endpoints
├── frontend/              # User interface
├── tests/                 # Test suites
├── docs/                  # Documentation
├── requirements.txt       # Dependencies
└── docker-compose.yml     # Container setup
```

## 🚀 Quick Start

```bash
# Clone the repository
git clone https://github.com/yourusername/supplier-diversity-chatbot.git
cd supplier-diversity-chatbot

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
cp .env.example .env
# Edit .env with your API keys and configuration

# Run the chatbot
python src/main.py
```

## 🔧 Configuration

Create a `.env` file with the following variables:

```env
OPENAI_API_KEY=your_openai_api_key
DATABASE_URL=your_database_url
VECTOR_DB_URL=your_vector_database_url
```

## 📈 Key Metrics Tracked

- **PO Percentage**: Current percentage of POs going to small businesses
- **Target Gap**: Number of POs needed to reach diversity targets
- **Supplier Analysis**: Top opportunities for supplier transitions
- **Trend Analysis**: Historical performance and projections

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🎓 Acknowledgments

- Cal Poly SLO AI Summer Camp
- Supplier Diversity Analysis Project
- Small Business Procurement Initiative

---

**Built with ❤️ for improving supplier diversity and small business participation**
