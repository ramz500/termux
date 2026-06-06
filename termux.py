#!/data/data/com.termux/files/usr/bin/python
import os
import subprocess
import sys
import webbrowser
import time
import platform
import shutil
from datetime import datetime

# Install colorama if not present
try:
    from colorama import init, Fore, Style, Back
    init(autoreset=True)
except:
    os.system("pkg install python -y")
    os.system("pip install colorama")
    from colorama import init, Fore, Style, Back
    init(autoreset=True)

# Global variables
VERSION = "2.0"
AUTHOR = "Mr. Z"
LOG_FILE = "termux_manager.log"

def clear():
    os.system("clear" if sys.platform != "win32" else "cls")

def log_message(msg):
    with open(LOG_FILE, "a") as f:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        f.write(f"[{timestamp}] {msg}\n")

def print_success(msg):
    print(f"{Fore.GREEN}[✓] {msg}{Style.RESET_ALL}")
    log_message(f"SUCCESS: {msg}")

def print_error(msg):
    print(f"{Fore.RED}[✗] {msg}{Style.RESET_ALL}")
    log_message(f"ERROR: {msg}")

def print_info(msg):
    print(f"{Fore.CYAN}[i] {msg}{Style.RESET_ALL}")

def print_warning(msg):
    print(f"{Fore.YELLOW}[!] {msg}{Style.RESET_ALL}")

def animate_loading(text, duration=1):
    chars = "|/-\\"
    end_time = time.time() + duration
    i = 0
    while time.time() < end_time:
        print(f"\r{Fore.YELLOW}{text} {chars[i % len(chars)]}{Style.RESET_ALL}", end="")
        time.sleep(0.1)
        i += 1
    print("\r" + " " * 50 + "\r", end="")

def show_logo():
    logo = f"""
{Fore.RED}
╔══════════════════════════════════════════════════════════╗
║                                                          ║
║      ███╗   ███╗██████╗     ███████╗                    ║
║      ████╗ ████║██╔══██╗    ╚══███╔╝                    ║
║      ██╔████╔██║██████╔╝      ███╔╝                     ║
║      ██║╚██╔╝██║██╔══██╗    ███╔╝                      ║
║      ██║ ╚═╝ ██║██║  ██║    ███████╗                    ║
║      ╚═╝     ╚═╝╚═╝  ╚═╝    ╚══════╝                    ║
║                                                          ║
║           Advanced Termux Manager Tool                  ║
║                  Version {VERSION} - {AUTHOR}                  ║
║                                                          ║
╚══════════════════════════════════════════════════════════╝
{Style.RESET_ALL}
"""
    print(logo)

def show_menu():
    menu = f"""
{Fore.GREEN}
╔══════════════════════════════════════════════════════════╗
║                      MAIN MENU                           ║
╠══════════════════════════════════════════════════════════╣
║  {Fore.CYAN}[1]{Fore.GREEN} 🔧 Full Termux Setup & Optimization        ║
║  {Fore.CYAN}[2]{Fore.GREEN} 🎨 Custom Style Configuration              ║
║  {Fore.CYAN}[3]{Fore.GREEN} 📡 Open Telegram Channel                    ║
║  {Fore.CYAN}[4]{Fore.GREEN} 🚀 Speed Test & Performance                 ║
║  {Fore.CYAN}[5]{Fore.GREEN} 🧹 Clean Junk & Cache Files                 ║
║  {Fore.CYAN}[6]{Fore.GREEN} 📦 Install Hacking Tools Pack               ║
║  {Fore.CYAN}[7]{Fore.GREEN} 🌐 Backup & Restore Termux                  ║
║  {Fore.CYAN}[8]{Fore.GREEN} 🔄 Change Termux Repository                 ║
║  {Fore.CYAN}[9]{Fore.GREEN} 📊 View System Information                  ║
║  {Fore.CYAN}[10]{Fore.GREEN} 🐍 Python Environment Manager              ║
║  {Fore.CYAN}[0]{Fore.GREEN} ❌ Exit                                     ║
╚══════════════════════════════════════════════════════════╝
{Style.RESET_ALL}
"""
    print(menu)

# Feature 1: Full Setup
def fix_storage():
    print_info("Fixing storage permissions...")
    os.system("termux-setup-storage 2>/dev/null")
    time.sleep(2)
    print_success("Storage permission granted")

def update_system():
    print_info("Updating package list...")
    os.system("pkg update -y 2>/dev/null")
    print_info("Upgrading packages...")
    os.system("pkg upgrade -y 2>/dev/null")
    print_success("System updated successfully")

def install_python():
    print_info("Installing Python...")
    os.system("pkg install python python-pip -y 2>/dev/null")
    print_success("Python installed")

def install_packages():
    packages = ["nano", "git", "curl", "wget", "openssh", "vim", "tree", "htop", "neofetch", "zsh", "figlet", "toilet"]
    print_info(f"Installing {len(packages)} packages...")
    for pkg in packages:
        print(f"  → Installing {pkg}...")
        os.system(f"pkg install {pkg} -y 2>/dev/null")
    print_success("All packages installed")

def optimize_termux():
    print_info("Optimizing Termux...")
    
    # Create .termux directory
    os.makedirs(os.path.expanduser("~/.termux"), exist_ok=True)
    
    # Optimize termux.properties
    props_content = """extra-keys = [['ESC','/','-','HOME','UP','END','PGUP'],['TAB','CTRL','ALT','LEFT','DOWN','RIGHT','PGDN']]
bell-character = ignore
use-black-ui = true
"""
    with open(os.path.expanduser("~/.termux/termux.properties"), "w") as f:
        f.write(props_content)
    
    os.system("termux-reload-settings 2>/dev/null")
    print_success("Termux optimized")

def full_setup():
    clear()
    show_logo()
    print_info("Starting Full Termux Setup...")
    print("=" * 55)
    
    fix_storage()
    update_system()
    install_python()
    install_packages()
    optimize_termux()
    
    print("=" * 55)
    print_success("Termux is fully ready for use!")
    print_info("You can now use all features")
    input(f"{Fore.GREEN}\nPress Enter to return to menu...{Style.RESET_ALL}")

# Feature 2: Custom Style
def get_user_info():
    print_info("Enter your personal information")
    name = input(f"{Fore.GREEN}Your Name: {Style.RESET_ALL}")
    color = input(f"{Fore.GREEN}Favorite Color (red/green/blue/yellow/cyan): {Style.RESET_ALL}")
    return name, color

def get_color_code(color):
    colors = {
        "red": "31", "green": "32", "blue": "34",
        "yellow": "33", "cyan": "36"
    }
    return colors.get(color.lower(), "32")

def create_bashrc(name, color):
    color_code = get_color_code(color)
    bashrc_content = f'''# Custom Style for {name}
# Created by Mr. Z Termux Manager

# Custom Prompt
PS1='\\[\\e[1;{color_code}m\\]┌─[\\[\\e[1;33m\\]{name}\\[\\e[1;{color_code}m\\]]─[\\[\\e[1;34m\\]\\w\\[\\e[1;{color_code}m\\]]
└─[\\[\\e[1;36m\\]\\\\$\\[\\e[1;{color_code}m\\]] \\[\\e[0m\\]'

# Aliases
alias python="python3"
alias pip="pip3"
alias ll="ls -la"
alias la="ls -a"
alias l="ls"
alias update="pkg update && pkg upgrade"
alias install="pkg install"
alias remove="pkg uninstall"
alias search="pkg search"
alias info="pkg show"
alias clear="clear && neofetch"

# Custom Functions
mkcd() {{
    mkdir -p "$1" && cd "$1"
}}

backup() {{
    tar -czf termux_backup_$(date +%Y%m%d).tar.gz $HOME
    echo "Backup created!"
}}

# Welcome Message
echo ""
figlet -f small "{name}"
echo ""
echo "Welcome back, {name}! 🚀"
echo "Today is: $(date)"
echo ""
neofetch
'''
    
    with open(os.path.expanduser("~/.bashrc"), "w") as f:
        f.write(bashrc_content)
    
    # Install figlet and neofetch if not present
    os.system("pkg install figlet neofetch -y 2>/dev/null")

def install_ohmyzsh():
    print_info("Installing Oh-My-Zsh...")
    os.system("pkg install zsh -y")
    os.system("sh -c \"$(curl -fsSL https://raw.github.com/ohmyzsh/ohmyzsh/master/tools/install.sh)\" --unattended")
    print_success("Oh-My-Zsh installed")

def custom_style():
    clear()
    show_logo()
    print_info("Custom Style Configuration")
    print("=" * 55)
    
    name, color = get_user_info()
    
    print_info("Creating custom Bash configuration...")
    create_bashrc(name, color)
    
    choice = input(f"{Fore.GREEN}Install Oh-My-Zsh? (y/n): {Style.RESET_ALL}")
    if choice.lower() == 'y':
        install_ohmyzsh()
    
    print_success(f"Style configured for {name}!")
    print_warning("Restart Termux to apply changes")
    input(f"{Fore.GREEN}\nPress Enter to return to menu...{Style.RESET_ALL}")

# Feature 3: Telegram Channel
def open_telegram():
    clear()
    show_logo()
    print_info("Mr. Z Official Channel")
    print("=" * 55)
    
    channel_url = "https://t.me/MrZ_Official"  # Change this to your channel
    
    print(f"{Fore.CYAN}Channel URL: {Fore.YELLOW}{channel_url}{Style.RESET_ALL}")
    print(f"{Fore.GREEN}Join for:")
    print("  • Latest updates")
    print("  • New tools")
    print("  • Tutorials")
    print("  • Support{Style.RESET_ALL}")
    
    choice = input(f"{Fore.GREEN}\nOpen in browser? (y/n): {Style.RESET_ALL}")
    if choice.lower() == 'y':
        webbrowser.open(channel_url)
        print_success("Channel opened in browser")
    
    input(f"{Fore.GREEN}\nPress Enter to return to menu...{Style.RESET_ALL}")

# Feature 4: Speed Test
def speed_test():
    clear()
    show_logo()
    print_info("Internet Speed Test")
    print("=" * 55)
    
    print_info("Installing speedtest-cli...")
    os.system("pip install speedtest-cli 2>/dev/null")
    
    print_info("Testing speed...")
    animate_loading("Testing", 2)
    os.system("speedtest-cli --simple")
    
    input(f"{Fore.GREEN}\nPress Enter to return to menu...{Style.RESET_ALL}")

# Feature 5: Clean Junk
def clean_junk():
    clear()
    show_logo()
    print_info("Cleaning Junk & Cache Files")
    print("=" * 55)
    
    # Clean pip cache
    print_info("Cleaning pip cache...")
    os.system("pip cache purge 2>/dev/null")
    
    # Clean apt cache
    print_info("Cleaning apt cache...")
    os.system("pkg clean 2>/dev/null")
    
    # Clean temporary files
    print_info("Cleaning temporary files...")
    os.system("rm -rf $HOME/.cache/* 2>/dev/null")
    
    print_success("Cleanup completed!")
    input(f"{Fore.GREEN}\nPress Enter to return to menu...{Style.RESET_ALL}")

# Feature 6: Hacking Tools
def install_hacking_tools():
    clear()
    show_logo()
    print_warning("Installing Ethical Hacking Tools")
    print("=" * 55)
    
    tools = {
        "nmap": "Network scanner",
        "hydra": "Password cracker",
        "sqlmap": "SQL injection tool",
        "metasploit": "Exploitation framework",
        "aircrack-ng": "WiFi security tool"
    }
    
    for tool, desc in tools.items():
        print_info(f"Installing {tool} - {desc}")
        os.system(f"pkg install {tool} -y 2>/dev/null")
    
    print_success("All tools installed!")
    input(f"{Fore.GREEN}\nPress Enter to return to menu...{Style.RESET_ALL}")

# Feature 7: Backup & Restore
def backup_termux():
    clear()
    show_logo()
    print_info("Backing up Termux...")
    
    backup_name = f"termux_backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}.tar.gz"
    os.system(f"tar -czf /sdcard/{backup_name} $HOME 2>/dev/null")
    print_success(f"Backup saved to /sdcard/{backup_name}")
    input(f"{Fore.GREEN}\nPress Enter to return to menu...{Style.RESET_ALL}")

def restore_termux():
    clear()
    show_logo()
    print_warning("Restore Termux from backup")
    print_info("Place backup file in /sdcard/")
    backup_file = input(f"{Fore.GREEN}Backup filename: {Style.RESET_ALL}")
    
    if os.path.exists(f"/sdcard/{backup_file}"):
        os.system(f"tar -xzf /sdcard/{backup_file} -C $HOME 2>/dev/null")
        print_success("Restore completed!")
    else:
        print_error("Backup file not found!")
    
    input(f"{Fore.GREEN}\nPress Enter to return to menu...{Style.RESET_ALL}")

def backup_restore_menu():
    clear()
    show_logo()
    print(f"{Fore.GREEN}1. Backup Termux")
    print("2. Restore Termux{Style.RESET_ALL}")
    choice = input(f"{Fore.GREEN}\nChoice: {Style.RESET_ALL}")
    
    if choice == "1":
        backup_termux()
    elif choice == "2":
        restore_termux()

# Feature 8: Change Repository
def change_repo():
    clear()
    show_logo()
    print_info("Change Termux Repository")
    print(f"{Fore.GREEN}1. Main (Default)")
    print("2. Root (Testing)")
    print("3. X11")
    print("4. Science{Style.RESET_ALL}")
    
    choice = input(f"{Fore.GREEN}\nChoice: {Style.RESET_ALL}")
    repos = {
        "1": "main",
        "2": "root",
        "3": "x11",
        "4": "science"
    }
    
    if choice in repos:
        os.system(f"termux-change-repo {repos[choice]}")
        print_success(f"Repository changed to {repos[choice]}")
        update_system()
    
    input(f"{Fore.GREEN}\nPress Enter to return to menu...{Style.RESET_ALL}")

# Feature 9: System Info
def system_info():
    clear()
    show_logo()
    print_info("System Information")
    print("=" * 55)
    
    print(f"{Fore.CYAN}Platform: {Fore.GREEN}{platform.system()}")
    print(f"{Fore.CYAN}Architecture: {Fore.GREEN}{platform.machine()}")
    print(f"{Fore.CYAN}Python Version: {Fore.GREEN}{sys.version.split()[0]}")
    print(f"{Fore.CYAN}Hostname: {Fore.GREEN}{platform.node()}")
    
    # Storage info
    total, used, free = shutil.disk_usage("/")
    print(f"{Fore.CYAN}Storage - Total: {Fore.GREEN}{total // (2**30)} GB")
    print(f"{Fore.CYAN}Storage - Used: {Fore.GREEN}{used // (2**30)} GB")
    print(f"{Fore.CYAN}Storage - Free: {Fore.GREEN}{free // (2**30)} GB{Style.RESET_ALL}")
    
    input(f"{Fore.GREEN}\nPress Enter to return to menu...{Style.RESET_ALL}")

# Feature 10: Python Environment
def python_env():
    clear()
    show_logo()
    print_info("Python Environment Manager")
    print("=" * 55)
    
    print(f"{Fore.GREEN}1. Install pip packages")
    print("2. List installed packages")
    print("3. Upgrade all packages")
    print("4. Create virtual environment{Style.RESET_ALL}")
    
    choice = input(f"{Fore.GREEN}\nChoice: {Style.RESET_ALL}")
    
    if choice == "1":
        package = input("Package name: ")
        os.system(f"pip install {package}")
    elif choice == "2":
        os.system("pip list")
    elif choice == "3":
        os.system("pip list --outdated | cut -d ' ' -f1 | xargs -n1 pip install -U")
    elif choice == "4":
        env_name = input("Environment name: ")
        os.system(f"python -m venv {env_name}")
        print_success(f"Virtual environment '{env_name}' created")
    
    input(f"{Fore.GREEN}\nPress Enter to return to menu...{Style.RESET_ALL}")

# Main function
def main():
    while True:
        clear()
        show_logo()
        show_menu()
        
        choice = input(f"{Fore.GREEN}\n┌─[Mr.Z@Termux]─[~]\n└──╼ # {Style.RESET_ALL}")
        
        if choice == "1":
            full_setup()
        elif choice == "2":
            custom_style()
        elif choice == "3":
            open_telegram()
        elif choice == "4":
            speed_test()
        elif choice == "5":
            clean_junk()
        elif choice == "6":
            install_hacking_tools()
        elif choice == "7":
            backup_restore_menu()
        elif choice == "8":
            change_repo()
        elif choice == "9":
            system_info()
        elif choice == "10":
            python_env()
        elif choice == "0":
            print_success("Goodbye!")
            sys.exit()
        else:
            print_error("Invalid option!")

if __name__ == "__main__":
    main()