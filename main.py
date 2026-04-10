#!/usr/bin/env python3
"""
EB Games Canada Monitor & Checkout Bot
Main Entry Point
"""

import sys
import customtkinter as ctk
from gui.main_window import EBGamesBot


def main():
    """Main entry point for the application"""
    # Set appearance mode and color theme
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")
    
    # Create and run the application
    app = EBGamesBot()
    app.mainloop()


if __name__ == "__main__":
    main()
