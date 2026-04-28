# AI Vendor Evaluator
### Enterprise-Grade AI Tool Assessment for Swiss & European Markets
 
![Python](https://img.shields.io/badge/Python-3.13+-blue?logo=python)
![Flask](https://img.shields.io/badge/Flask-Web%20App-lightgrey?logo=flask)
![LLaMA](https://img.shields.io/badge/LLaMA%203.3-70B-purple)
![License](https://img.shields.io/badge/License-MIT-green)
 
---
 
## Overview
 
**AI Vendor Evaluator** is a consultant-grade web application that helps enterprises assess and compare AI vendors across six critical business dimensions — with a specific focus on Swiss and European regulatory requirements including GDPR, data sovereignty, and sector-specific compliance.
 
Built for decision-makers who need structured, defensible analysis before committing to an AI vendor — not marketing material.
 
---
 
## The Problem It Solves
 
Enterprises adopting AI tools face a common challenge: vendor selection is often driven by demos and pricing, not by systematic evaluation of compliance risk, integration complexity, or long-term lock-in. This is especially critical in Switzerland and the EU, where data residency laws and regulatory frameworks add significant complexity.
 
This tool brings a structured consulting methodology to that decision — powered by AI, delivered in minutes.
 
---
 
## Features
 
- **Six-dimension scoring framework** tailored to enterprise and regulatory contexts
- **AI-generated reasoning** for each score using LLaMA 3.3 70B via Groq
- **Downloadable PDF report** formatted for professional use and stakeholder sharing
- **Industry-specific evaluation** across Banking, Healthcare, Public Sector, Legal, and more
- **Swiss/EU regulatory alignment** built into every evaluation as a core dimension
- Clean, professional web interface — no technical knowledge required to use
---
 
## Evaluation Dimensions
 
| Dimension | What It Assesses |
|-----------|-----------------|
| Data Sovereignty & Compliance | Where data is stored, processed, and who can access it |
| Cost & Licensing | Total cost of ownership, pricing model transparency |
| Integration Complexity | Effort required to connect with existing enterprise systems |
| Vendor Lock-in Risk | Portability, exit costs, and dependency exposure |
| AI Capability Fit | Relevance of AI features to the company's actual use cases |
| Swiss/EU Regulatory Alignment | GDPR, Swiss DSG, sector-specific regulatory fit |
 
---
 
## Tech Stack
 
- **Backend:** Python, Flask
- **AI Engine:** LLaMA 3.3 70B via Groq API
- **PDF Generation:** ReportLab
- **Environment Management:** python-dotenv
---
 
## Getting Started
 
### Prerequisites
- Python 3.11+
- A free [Groq API key](https://console.groq.com)
### Installation
 
```bash
# Clone the repository
git clone https://github.com/sbethala-stack/ai-vendor-evaluator.git
cd ai-vendor-evaluator
 
# Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
 
# Install dependencies
pip install -r requirements.txt
 
# Set up environment variables
cp .env.example .env
# Add your Groq API key to .env
```
 
### Run the App
 
```bash
python app.py
```
 
Open your browser at `http://127.0.0.1:5000`
 
---
 
## How to Use
 
1. Enter the AI vendor name you want to evaluate (e.g. Microsoft Copilot, Mistral AI, Google Gemini)
2. Select your industry and company size
3. Describe your company profile and key requirements
4. Click **Generate Evaluation Report**
5. Download your PDF report
---
 
## Sample Output
 
The generated PDF report includes:
- Executive summary and overall verdict (RECOMMENDED / NEUTRAL / NOT RECOMMENDED)
- Scored table across all six dimensions with detailed reasoning
- Formatted for direct use in stakeholder presentations or procurement documentation
---
 
## Project Background
 
This project was built to demonstrate the practical application of AI in enterprise consulting workflows — specifically the vendor selection and technology assessment process that organizations undertake before AI adoption.
 
The evaluation framework is informed by 7+ years of enterprise technology implementation experience across banking, finance, and international organizations, with direct exposure to GDPR, PII handling requirements, and complex system integrations.
 
---
 
## Roadmap
 
- [ ] Multi-vendor comparison view (side-by-side scoring)
- [ ] Export to PowerPoint for boardroom presentations
- [ ] Custom dimension weighting by industry
- [ ] Historical report storage and trend analysis
- [ ] Integration with public vendor compliance databases
---
 
## Author
 
**S. Bethala | AI & Enterprise Consulting**  
GitHub: [@sbethala-stack](https://github.com/sbethala-stack)
 
---
 
## License
 
MIT License — free to use, modify, and distribute.
