import sys
import io

# Fix Windows terminal encoding for Unicode/emoji support
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

from chatbot import AIChatbot

# ANSI color codes for terminal formatting
COLOR_BLUE = "\033[94m"
COLOR_GREEN = "\033[92m"
COLOR_YELLOW = "\033[93m"
COLOR_RED = "\033[91m"
COLOR_BOLD = "\033[1m"
COLOR_RESET = "\033[0m"

def print_separator(char: str = "-", length: int = 60, color: str = ""):
    """Prints a styled separator line."""
    print(f"{color}{char * length}{COLOR_RESET}")

def print_help():
    """Prints list of helper commands."""
    print(f"\n{COLOR_YELLOW}Available Commands:{COLOR_RESET}")
    print(f"  {COLOR_BOLD}/exit{COLOR_RESET} or {COLOR_BOLD}/quit{COLOR_RESET}   - Close the chatbot application.")
    print(f"  {COLOR_BOLD}/clear{COLOR_RESET}            - Wipe conversation memory to start fresh.")
    print(f"  {COLOR_BOLD}/help{COLOR_RESET}             - Display this command reference.")
    print_separator("-", 50, COLOR_YELLOW)
    print()

def main():
    """Main execution loop for the CLI chatbot interface."""
    # Print welcome header
    print_separator("=", 65, COLOR_BLUE)
    print(f"{COLOR_BOLD}{COLOR_BLUE}        >> WELCOME TO THE SIMPLE AI CHAT ASSISTANT <<{COLOR_RESET}")
    print(f"{COLOR_BLUE}                 Powered by Gemini Flash Lite{COLOR_RESET}")
    print_separator("=", 65, COLOR_BLUE)
    print(f"Commands: {COLOR_BOLD}/help{COLOR_RESET} | {COLOR_BOLD}/clear{COLOR_RESET} | {COLOR_BOLD}/exit{COLOR_RESET}")
    print_separator("-", 65, COLOR_BLUE)
    print()

    # Initialize the Chatbot
    try:
        bot = AIChatbot()
        print(f"{COLOR_GREEN}[OK] Chatbot successfully initialized! Memory loaded.{COLOR_RESET}\n")
    except ValueError as ve:
        print(f"{COLOR_RED}{COLOR_BOLD}[Configuration Error]{COLOR_RESET} {ve}", file=sys.stderr)
        print(f"{COLOR_YELLOW}Hint: Copy .env.example to .env and fill in your GEMINI_API_KEY.{COLOR_RESET}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"{COLOR_RED}{COLOR_BOLD}[Error Initializing Chatbot]{COLOR_RESET} {e}", file=sys.stderr)
        sys.exit(1)

    # Chat loop
    while True:
        try:
            # Read input from user
            user_input = input(f"{COLOR_BOLD}{COLOR_BLUE}You > {COLOR_RESET}")
        except (KeyboardInterrupt, EOFError):
            # Gracefully handle Ctrl+C or EOF (Ctrl+D/Z)
            print(f"\n\n{COLOR_YELLOW}Exiting chat. Goodbye!{COLOR_RESET}")
            break

        # Sanitize input
        prompt = user_input.strip()
        if not prompt:
            continue

        # Handle commands
        if prompt.lower() in ("/exit", "/quit"):
            print(f"\n{COLOR_YELLOW}Exiting chat. Goodbye!{COLOR_RESET}")
            break
        elif prompt.lower() == "/clear":
            try:
                bot.reset_session()
                print(f"\n{COLOR_YELLOW}[INFO] Memory wiped. Conversation history has been reset.{COLOR_RESET}\n")
            except Exception as e:
                print(f"\n{COLOR_RED}[Error resetting memory]: {e}{COLOR_RESET}\n")
            continue
        elif prompt.lower() == "/help":
            print_help()
            continue

        # Send API request
        try:
            print(f"{COLOR_YELLOW}AI is typing...{COLOR_RESET}", end="\r", flush=True)
            response = bot.send_prompt(prompt)

            # Clear the "AI is typing..." message
            print(" " * 20, end="\r", flush=True)

            # Print AI response
            print(f"{COLOR_BOLD}{COLOR_GREEN}AI > {COLOR_RESET}", end="")
            print(response)
            print()
        except RuntimeError as re:
            print(" " * 20, end="\r", flush=True)
            print(f"\n{COLOR_RED}{COLOR_BOLD}[Error]:{COLOR_RESET} {re}\n")
        except Exception as e:
            print(" " * 20, end="\r", flush=True)
            print(f"\n{COLOR_RED}{COLOR_BOLD}[Unexpected Error]:{COLOR_RESET} {e}\n")

if __name__ == "__main__":
    main()
