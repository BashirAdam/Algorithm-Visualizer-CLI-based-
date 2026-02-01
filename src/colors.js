/**
 * ANSI color codes for terminal output
 */

export const colors = {
  reset: '\x1b[0m',
  bright: '\x1b[1m',
  dim: '\x1b[2m',
  
  // Foreground colors
  black: '\x1b[30m',
  red: '\x1b[31m',
  green: '\x1b[32m',
  yellow: '\x1b[33m',
  blue: '\x1b[34m',
  magenta: '\x1b[35m',
  cyan: '\x1b[36m',
  white: '\x1b[37m',
  
  // Bright foreground colors
  brightRed: '\x1b[91m',
  brightGreen: '\x1b[92m',
  brightYellow: '\x1b[93m',
  brightBlue: '\x1b[94m',
  brightMagenta: '\x1b[95m',
  brightCyan: '\x1b[96m',
  brightWhite: '\x1b[97m',
  
  // Background colors
  bgBlack: '\x1b[40m',
  bgRed: '\x1b[41m',
  bgGreen: '\x1b[42m',
  bgYellow: '\x1b[43m',
  bgBlue: '\x1b[44m',
  bgMagenta: '\x1b[45m',
  bgCyan: '\x1b[46m',
  bgWhite: '\x1b[47m',
};

/**
 * Colorize a string with ANSI codes
 * @param {string} text - Text to colorize
 * @param {string} color - Color code
 * @returns {string} Colorized text
 */
export function colorize(text, color) {
  return `${color}${text}${colors.reset}`;
}

/**
 * Create a colored bar visualization
 * @param {number} value - The value to represent
 * @param {number} maxValue - The maximum possible value
 * @param {number} width - Width of the bar
 * @param {string} color - Color of the bar
 * @returns {string} Bar visualization
 */
export function createBar(value, maxValue, width = 20, color = colors.cyan) {
  const percentage = Math.min(value / maxValue, 1);
  const filledWidth = Math.round(width * percentage);
  const emptyWidth = width - filledWidth;
  
  const filled = colorize('█'.repeat(filledWidth), color);
  const empty = colorize('░'.repeat(emptyWidth), color === colors.cyan ? colors.dim : colors.dim);
  
  return filled + empty;
}
