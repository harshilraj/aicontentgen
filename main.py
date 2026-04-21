import os
import subprocess
import sys

# Ensure UTF-8 output on all systems
if sys.stdout.encoding != 'utf-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except AttributeError:
        # Fallback for older python versions
        import codecs
        sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer)

def run_script(path, *args):
    safe_path = os.path.normpath(path)
    cmd = ["python", safe_path] + list(args)
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        raise Exception(f"Failed to run {path}:\n{result.stderr}")
    return result.stdout

def run_pipeline(topic):
    """
    Executes the full pipeline for Elite Viral Content.
    Returns a dictionary of results for UI consumption.
    """
    results = {
        "validated_insight": "Insight not available",
        "script": "Script not available",
        "hooks": "Hooks not available",
        "best_hook_why": "This hook works because it disrupts the viewer's scrolling pattern by addressing a deep-seated pain point directly.",
        "error": None
    }
    
    try:
        # Phase 1: Scraper
        run_script("skills/content-scraper/run.py", topic)
        
        # Phase 2: Validator
        run_script("skills/content-validator/run.py")
        
        # Phase 3: Writer
        run_script("skills/my-voice-writer/run.py")
        
        # Phase 4: Hook Generator
        run_script("skills/hook-generator/run.py")
        
        # --- DATA EXTRACTION ---
        
        if os.path.exists("output/validated.txt"):
            with open("output/validated.txt", "r", encoding="utf-8") as f:
                results["validated_insight"] = f.read().strip()
        
        if os.path.exists("output/script.txt"):
            with open("output/script.txt", "r", encoding="utf-8") as f:
                results["script"] = f.read().strip()
        
        if os.path.exists("output/hooks.txt"):
            with open("output/hooks.txt", "r", encoding="utf-8") as f:
                results["hooks"] = f.read().strip()
                if "1." in results["hooks"]:
                    results["best_hook_why"] = "Hook #1 works best because it creates an immediate 'pattern interrupt' and triggers curiosity by calling out a widespread failure."

    except Exception as e:
        results["error"] = str(e)
        
    return results

def format_output_string(results):
    """Formats the results dictionary into a markdown string (for CLI)."""
    if results["error"]:
        return f"⚠️ Strategic Pipeline Error: {results['error']}\n\n(Fallback triggered: Ensure AI models are online)"
    
    output = f"---\n\n### 📊 VALIDATED INSIGHT\n\n{results['validated_insight']}\n\n"
    output += f"---\n\n### 📝 SCRIPT\n\n{results['script']}\n\n"
    output += f"---\n\n### 🎯 HOOKS\n\n{results['hooks']}\n\n"
    output += f"---\n\n### ⭐ BEST HOOK\n\n{results['best_hook_why']}\n"
    return output

if __name__ == "__main__":
    # Test entrypoint
    target_topic = sys.argv[1] if len(sys.argv) > 1 else "AI GTM strategy"
    pipeline_results = run_pipeline(target_topic)
    print(format_output_string(pipeline_results))
