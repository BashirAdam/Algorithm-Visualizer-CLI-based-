"""ANSI color codes for terminal visualization."""

class Colors:
    """ANSI color codes for various visualization elements."""
    
    # Text colors
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    MAGENTA = '\033[95m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    
    # Background colors
    BG_RED = '\033[101m'
    BG_GREEN = '\033[102m'
    BG_YELLOW = '\033[103m'
    BG_BLUE = '\033[104m'
    BG_MAGENTA = '\033[105m'
    BG_CYAN = '\033[106m'
    
    # Formatting
    BOLD = '\033[1m'
    DIM = '\033[2m'
    RESET = '\033[0m'
    
    # Gradient-like colors
    DARK_GRAY = '\033[90m'
    LIGHT_GRAY = '\033[37m'
    
    @staticmethod
    def colorize(text, color):
        """Return colored text with automatic reset."""
        return f"{color}{text}{Colors.RESET}"
    
    @staticmethod
    def highlight(text, bg_color, text_color=WHITE, bold=True):
        """Return text with background and text color."""
        bold_code = Colors.BOLD if bold else ''
        return f"{bg_color}{bold_code}{text_color}{text}{Colors.RESET}"
