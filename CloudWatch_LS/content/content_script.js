// --- 1. Configuration ---
// The URL of your local backend API (must match your manifest.json)
const API_ENDPOINT = 'http://127.0.0.1:8080/analyze';

// --- 2. Create the Tooltip Element ---
// We create one single div for the tooltip and reuse it.
const tooltip = document.createElement('div');
tooltip.id = 'log-analyzer-tooltip';
tooltip.style.display = 'none'; // Start hidden
document.body.appendChild(tooltip);

let currentHoveredElement = null; // Track what we are hovering
let analysisTimer = null; // Timer to add a small delay

// --- 3. Mouse Over Listener (The "Capture") ---
// Listen for the mouse moving anywhere on the page
document.addEventListener('mouseover', (event) => {
  const target = event.target;

  // Check if we're hovering a new, valid element
  if (target === currentHoveredElement) {
    return; // We are still on the same element, do nothing
  }
  currentHoveredElement = target;

  // Get the text from the hovered element
  const logText = target.innerText;

  // --- Filter out bad/short text ---
  // If the text is empty, too short, or clearly not a log, ignore it.
  if (!logText || logText.trim().length < 10 || logText.length > 1000) {
    tooltip.style.display = 'none';
    return;
  }

  // --- Add a small delay (e.g., 500ms) ---
  // This prevents spamming the API just by moving the mouse quickly.
  // We only send the request if the user *pauses* on a log.
  
  // Clear any previous timer
  if (analysisTimer) {
    clearTimeout(analysisTimer);
  }

  // Start a new timer
  analysisTimer = setTimeout(() => {
    // Show a "Loading..." message in the tooltip
    tooltip.textContent = 'Analyzing...';
    tooltip.className = 'log-analyzer-loading';
    tooltip.style.display = 'block';

    // Call the function to send text to the backend
    analyzeLogText(logText);

  }, 500); // 500ms delay

  // Position the tooltip near the mouse
  updateTooltipPosition(event);
});

// --- 4. Mouse Move Listener (Positioning) ---
// Update the tooltip position as the mouse moves
document.addEventListener('mousemove', (event) => {
  if (tooltip.style.display === 'block') {
    updateTooltipPosition(event);
  }
});

// --- 5. Mouse Out Listener (The "Hide") ---
// Hide the tooltip and clear timers when the mouse leaves an element
document.addEventListener('mouseout', () => {
  if (analysisTimer) {
    clearTimeout(analysisTimer); // Stop the pending API call
  }
  tooltip.style.display = 'none'; // Hide the tooltip
  currentHoveredElement = null;
});


// --- 6. Helper Functions ---

// Function to position the tooltip next to the cursor
function updateTooltipPosition(event) {
  tooltip.style.left = `${event.pageX + 15}px`;
  tooltip.style.top = `${event.pageY + 15}px`;
}

// Function to send the log text to your local backend
async function analyzeLogText(text) {
  try {
    const response = await fetch(API_ENDPOINT, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ log_text: text }),
    });

    if (!response.ok) {
      throw new Error(`API error: ${response.statusText}`);
    }

    const result = await response.json();

    // Update the tooltip with the verdict
    tooltip.textContent = `${result.status}: ${result.reason}`;
    
    // Change style based on status
    tooltip.className = `log-analyzer-${result.status.toLowerCase()}`;

  } catch (error) {
    console.error('Log Analyzer Error:', error);
    tooltip.textContent = 'Error: Could not analyze';
    tooltip.className = 'log-analyzer-error';
  }
}