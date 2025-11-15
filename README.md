# CloudWatch Log Analyzer - Documentation

## Project Overview

CloudWatch Log Analyzer is a browser extension (Chrome/Edge) paired with a Flask backend that provides real-time analysis of AWS CloudWatch log entries. The extension detects log text on web pages and sends it to a local backend server for analysis, displaying instant feedback via a tooltip overlay.

---

## Table of Contents

1. [Architecture](#architecture)
2. [Project Structure](#project-structure)
3. [Components](#components)
4. [Installation & Setup](#installation--setup)
5. [Usage Guide](#usage-guide)
6. [API Reference](#api-reference)
7. [Customization](#customization)
8. [Troubleshooting](#troubleshooting)

---

## Architecture

The project consists of two main components:

1. **Browser Extension** (Frontend)
   - Manifest V3 Chrome Extension
   - Content script for detecting and analyzing log text
   - Popup UI for toggling analysis on/off

2. **Flask Backend** (Backend)
   - REST API server running on `http://127.0.0.1:8080`

### Data Flow

```
User hovers over log text on webpage
         ↓
Content Script detects text (after 500ms delay)
         ↓
Sends POST request to Flask backend
         ↓
Backend analyzes log text
         ↓
Returns verdict (status + reason)
         ↓
Tooltip displays result with color-coded styling
```

---

## Project Structure

```
CloudWatch_LS/
│
├── sumit_ML.py                    # Flask backend server
│
└── CloudWatch_LS/                 # Browser extension directory
    │
    ├── manifest.json              # Extension configuration
    │
    ├── content/
    │   ├── content_script.js      # Main log detection & analysis logic
    │   └── content_style.css      # Tooltip styling
    │
    ├── popup/
    │   ├── popup.html             # Extension popup UI
    │   └── popup.js               # Toggle functionality
    │
    └── icons/
        ├── icon16.png             # Extension icon (16x16)
        ├── icon48.png             # Extension icon (48x48)
        └── icon128.png            # Extension icon (128x128)
```

---

## Components

### 1. Backend Server (`sumit_ML.py`)

**Purpose:** Analyzes log text and returns security verdicts.

#### Key Features:
-

#### Code Structure:

```python
@app.route('/analyze', methods=['POST'])
def analyze_log():
    # Receives JSON: { "log_text": "..." }
    # Returns JSON: { "status": "...", "reason": "..." }
```

#### Response Format:

```json
{
  "status": "Safe|Suspicious|Malicious",
  "reason": "Explanation of the verdict"
}
```

---

### 2. Extension Manifest (`manifest.json`)

**Purpose:** Configures the browser extension.

#### Key Configurations:

| Property | Value | Description |
|----------|-------|-------------|
| `manifest_version` | 3 | Uses Chrome Manifest V3 |
| `name` | "Link Detector" | Extension name |
| `version` | "1.0" | Current version |
| `permissions` | `["storage"]` | Chrome storage access |
| `host_permissions` | `["http://127.0.0.1:8080/*"]` | Backend API access |
| `matches` | `["<all_urls>"]` | Runs on all websites |

---

### 3. Content Script (`content/content_script.js`)

**Purpose:** Detects log text and manages tooltip display.

#### Key Functions:

##### `analyzeLogText(text)`
```javascript
async function analyzeLogText(text)
```
- Sends log text to backend API
- Updates tooltip with verdict
- Handles errors gracefully

##### Event Listeners:

1. **`mouseover`** - Triggers when hovering over elements

2. **`mousemove`** - Updates tooltip position

3. **`mouseout`** - Hides tooltip

#### Configuration:

```javascript
const API_ENDPOINT = 'http://127.0.0.1:8080/analyze';
const HOVER_DELAY = 500; // milliseconds
const MIN_TEXT_LENGTH = 10;
const MAX_TEXT_LENGTH = 1000;
```

---

### 5. Popup UI (`popup/popup.html` & `popup.js`)

**Purpose:** Provides user control over the extension.

#### Features:

1. **Toggle Switch**
   - Enables/disables real-time analysis
   - State persists using Chrome Storage API
   - Default: Enabled y

#### JavaScript Functionality (`popup.js`):

```javascript
// Load saved preference
chrome.storage.sync.get('analyzerEnabled', (data) => {
  enableToggle.checked = (data.analyzerEnabled !== false);
});

// Save on change
enableToggle.addEventListener('change', () => {
  chrome.storage.sync.set({ analyzerEnabled: isEnabled });
});
```

**Note:** The TODO comment indicates planned functionality to communicate with content script.

---

## Installation & Setup

### Prerequisites

- Python 3.7+
- Flask and Flask-CORS packages
- Chrome or Edge browser

### Backend Setup

1. **Install dependencies:**
   ```bash
   pip install flask flask-cors
   ```

2. **Run the server:**
   ```bash
   python sumit_ML.py
   ```

3. **Verify server is running:**
   - Console should display: "Starting fake test server on http://127.0.0.1:8080..."
   - Server runs on port 8080

### Extension Installation

1. **Open Chrome/Edge:**
   - Navigate to `chrome://extensions/` (or `edge://extensions/`)

2. **Enable Developer Mode:**
   - Toggle "Developer mode" in the top-right corner

3. **Load Extension:**
   - Click "Load unpacked"
   - Select the `CloudWatch_LS/CloudWatch_LS` folder

4. **Verify Installation:**
   - Extension icon should appear in toolbar
   - Check for any errors in the extensions page

---

## Usage Guide

### Basic Workflow

1. **Start the Backend:**
   ```bash
   python sumit_ML.py
   ```

2. **Navigate to a Website:**
   - Any page with text content (CloudWatch logs, error messages, etc.)

3. **Hover Over Log Text:**
   - Move your mouse over text blocks
   - Wait 500ms for analysis to trigger

### Toggle Analysis On/Off

1. Click the extension icon in the toolbar
2. Use the toggle switch to enable/disable
3. Settings are saved automatically

---

## API Reference

### Endpoint: POST `/analyze`

**URL:** `http://127.0.0.1:8080/analyze`

**Request Headers:**
```
Content-Type: application/json
```

**Request Body:**
```json
{
  "log_text": "Your log text here"
}
```

**Response (Success):**
```json
{
  "status": "Safe",
  "reason": "TEST: Looks harmless."
}
```

**Error Handling:**
- Network errors: Tooltip displays "Error: Could not analyze"
- Invalid response: Logged to browser console

---

## Customization

### Modify Detection Thresholds

Edit `content_script.js`:

```javascript
// Change minimum text length
if (!logText || logText.trim().length < 10 || logText.length > 1000) {
  // Adjust these values: ^^                                  ^^^^
}
```

### Adjust Hover Delay

```javascript
analysisTimer = setTimeout(() => {
  // Your code
}, 500); // Change this value (milliseconds)
```

### Change Tooltip Colors

Edit `content_style.css`:

```css
.log-analyzer-safe {
  background-color: #28a745; /* Change this color */
}
```

### Extend Backend Analysis

Edit `sumit_ML.py`:

```python
# Add custom detection logic
if "custom_pattern" in log_text.lower():
    status_to_send = "Custom"
    reason_to_send = "Custom detection logic"
```

**Future Enhancement Suggestion:**
Replace keyword matching with ML models (scikit-learn, TensorFlow, etc.)

---

## Troubleshooting

### Common Issues

#### 1. "Error: Could not analyze" Tooltip

**Causes:**
- Backend server not running
- CORS configuration issue
- Network connectivity problem

**Solutions:**
- Verify server is running: `python sumit_ML.py`
- Check console for CORS errors
- Ensure `flask-cors` is installed

#### 2. Tooltip Not Appearing

**Causes:**
- Text too short/long (outside 10-1000 character range)
- Extension disabled
- Content script not injected

**Solutions:**
- Hover over larger text blocks
- Check extension is enabled in popup
- Reload the webpage
- Check browser console for errors

#### 3. Extension Not Loading

**Causes:**
- Manifest errors
- Missing files
- Incorrect folder selected

**Solutions:**
- Verify all files are present
- Check manifest.json syntax
- Load the `CloudWatch_LS/CloudWatch_LS` folder (not the parent)
- Check for errors in `chrome://extensions/`

#### 4. Backend Receiving No Requests

**Causes:**
- Wrong API endpoint URL
- Host permissions not granted
- CORS blocking requests

**Solutions:**
- Verify endpoint in `content_script.js` matches server
- Check `manifest.json` has `"host_permissions": ["http://127.0.0.1:8080/*"]`
- Monitor Flask console for incoming requests

---

## Development Notes

### Current State

This is a **test/prototype version** with the following characteristics:

- ✅ Functional browser extension
- ✅ Working Flask API integration
- ✅ Basic keyword-based detection
- ⚠️ Simple test logic (not production-ready)
- ⚠️ Toggle functionality partially implemented
- ⚠️ No actual ML model integration yet

### Planned Enhancements

Based on TODO comments in code:

1. **Enable/Disable Messaging:**
   - Implement communication between popup and content script
   - Dynamically start/stop hover listeners

2. **ML Model Integration:**
   - Replace keyword matching with trained models
   - Implement proper log classification algorithms
   - Add confidence scores to verdicts

3. **CloudWatch-Specific Features:**
   - Parse CloudWatch log format
   - Extract structured data (timestamps, log levels, etc.)
   - Pattern recognition for common AWS errors

---

## Technical Details

### Browser Compatibility

- **Chrome:** Version 88+ (Manifest V3 support)
- **Edge:** Version 88+ (Chromium-based)
- **Other Browsers:** Not supported (uses Chrome Extension API)

### Security

- **CORS:** Restricted to localhost backend
- **Host Permissions:** Limited to specific API endpoint
- **Storage:** Uses Chrome's secure sync storage
- **API:** Currently unencrypted (localhost only)

---

## License & Credits

**Project:** CloudWatch Log Analyzer  
**Version:** 1.0  
**Type:** Educational/Prototype

