// This script runs every time the popup is opened

document.addEventListener('DOMContentLoaded', () => {
  const enableToggle = document.getElementById('enableToggle');

  // 1. Load the user's saved preference
  // When the popup opens, check if the toggle should be on or off
  chrome.storage.sync.get('analyzerEnabled', (data) => {
    // 'data.analyzerEnabled' will be true, false, or undefined
    // We default to 'true' (enabled) if it's never been set
    enableToggle.checked = (data.analyzerEnabled !== false);
  });

  // 2. Save the user's preference on change
  // When the user clicks the toggle, save the new state
  enableToggle.addEventListener('change', () => {
    const isEnabled = enableToggle.checked;
    
    // Save this 'true' or 'false' value to Chrome's storage
    chrome.storage.sync.set({ analyzerEnabled: isEnabled });

    // TODO (Next Step): 
    // Send a message to the content_script.js to tell it
    // to stop or start listening for hover events.
    
    // Example:
    // chrome.tabs.query({ active: true, currentWindow: true }, (tabs) => {
    //   chrome.tabs.sendMessage(tabs[0].id, { action: "toggleEnabled", enabled: isEnabled });
    // });
  });
});