# Student Guide: Installing and Running Ollama on Windows (PowerShell)

This guide walks you through installing **Ollama** on a Windows computer, downloading a local Large Language Model (LLM), and running it using **Windows PowerShell**.

---

## Prerequisites

Before starting, make sure your computer meets these basic requirements:
* **Operating System:** Windows 10 or Windows 11
* **RAM:** At least **8 GB RAM** (16 GB+ recommended for smoother performance)
* **Free Disk Space:** At least **10 GB** of available storage
* **Internet Connection:** Required once to download Ollama and the model files (after that, models run completely offline)

---

## Step 1: Install Ollama on Windows

1. Open your web browser and go to the official Ollama website: [https://ollama.com/download](https://ollama.com/download)
2. Click **Download for Windows** to download `OllamaSetup.exe`.
3. Once downloaded, double-click **`OllamaSetup.exe`** and click **Install**.
4. Wait for the installation to finish. Once complete, Ollama will automatically run in the background (you will see a small llama icon in your Windows taskbar system tray).

---

## Step 2: Open Windows PowerShell and Verify Installation

1. Press the **Windows Key** on your keyboard, type **`PowerShell`**, and select **Windows PowerShell**.
2. Verify that Ollama is installed properly by typing the following command and pressing **Enter**:

   ```powershell
   ollama --version