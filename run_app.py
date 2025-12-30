import streamlit.web.cli as stcli
import os, sys

def resolve_path(path):
    if getattr(sys, "frozen", False):
        basedir = sys._MEIPASS
    else:
        basedir = os.path.dirname(__file__)
    return os.path.join(basedir, path)

if __name__ == "__main__":
    # Get the base directory (where the files are actually located)
    if getattr(sys, "frozen", False):
        basedir = sys._MEIPASS
    else:
        basedir = os.path.dirname(os.path.abspath(__file__))
    
    # CRITICAL: Change working directory to basedir so relative paths work
    os.chdir(basedir)
    
    # Extra safety: Force production mode and port via Env Vars
    os.environ["STREAMLIT_GLOBAL_DEVELOPMENT_MODE"] = "false"
    os.environ["STREAMLIT_SERVER_PORT"] = "8501"
    
    app_path = os.path.join("app", "main.py")
    
    # Streamlit parameters
    sys.argv = [
        "streamlit",
        "run",
        app_path,
        "--global.developmentMode=false",
        "--server.port=8501",
        "--server.headless=false",
        "--browser.gatherUsageStats=false",
    ]
    
    print(f"Working Directory: {os.getcwd()}")
    print(f"Starting LunetAI Forecasting from: {app_path}")
    sys.exit(stcli.main())
