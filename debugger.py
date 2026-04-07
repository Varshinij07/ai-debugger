import traceback

def debug_code(code, language):
    if language == "Python":
        try:
            exec(code)
            return "✅ No errors found!"
        except Exception as e:
            error_msg = traceback.format_exc()

            # Simple fix suggestions
            suggestion = ""

            if "NameError" in error_msg:
                suggestion = "🔹 You may have used a variable without defining it. Check variable names."

            elif "SyntaxError" in error_msg:
                suggestion = "🔹 There is a syntax mistake (missing bracket, colon, etc)."

            elif "TypeError" in error_msg:
                suggestion = "🔹 Type mismatch. Check variable types."

            else:
                suggestion = "🔹 Check your logic carefully."

            return f"""
❌ Error Detected:

{error_msg}

💡 Suggestion:
{suggestion}
"""

    else:
                return "⚠️ Debugging for this language is not supported in free mode."