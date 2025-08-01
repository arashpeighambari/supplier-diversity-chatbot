#!/usr/bin/env python3
"""
Supplier Diversity Chatbot - Main Entry Point

This is the main entry point for the Supplier Diversity Chatbot application.
It initializes the chatbot and starts the interactive session.
"""

import os
import sys
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def main():
    """Main function to start the chatbot application."""
    print("🤖 Supplier Diversity Chatbot")
    print("=" * 50)
    print("Welcome to the AI-powered supplier diversity assistant!")
    print("This chatbot helps analyze procurement data and optimize")
    print("small business participation in your supply chain.")
    print()
    print("Features:")
    print("• PO percentage analysis")
    print("• Target gap identification") 
    print("• Supplier transition recommendations")
    print("• Interactive data visualization")
    print()
    print("To get started, please run:")
    print("  streamlit run frontend/dashboard.py")
    print()
    print("Or use the API:")
    print("  python src/api/server.py")
    print("=" * 50)

if __name__ == "__main__":
    main()
