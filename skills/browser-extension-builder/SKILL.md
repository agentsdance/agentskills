---
name: browser-extension-builder
description: Build browser extensions for Chrome and Firefox. Use when the user needs to create browser add-ons, modify web pages, or add browser functionality.
---

# Browser Extension Builder

Create browser extensions for Chrome and Firefox.

## Extension Structure

```
my-extension/
├── manifest.json       # Extension manifest
├── popup/
│   ├── popup.html      # Popup UI
│   ├── popup.css
│   └── popup.js
├── content/
│   └── content.js      # Injected into pages
├── background/
│   └── service-worker.js
└── icons/
    ├── icon16.png
    ├── icon48.png
    └── icon128.png
```

## manifest.json (Manifest V3)

```json
{
  "manifest_version": 3,
  "name": "My Extension",
  "version": "1.0.0",
  "description": "A helpful browser extension",
  "permissions": [
    "storage",
    "activeTab",
    "scripting"
  ],
  "host_permissions": [
    "https://*.example.com/*"
  ],
  "action": {
    "default_popup": "popup/popup.html",
    "default_icon": {
      "16": "icons/icon16.png",
      "48": "icons/icon48.png",
      "128": "icons/icon128.png"
    }
  },
  "background": {
    "service_worker": "background/service-worker.js"
  },
  "content_scripts": [
    {
      "matches": ["https://*.example.com/*"],
      "js": ["content/content.js"],
      "css": ["content/content.css"]
    }
  ],
  "icons": {
    "16": "icons/icon16.png",
    "48": "icons/icon48.png",
    "128": "icons/icon128.png"
  }
}
```

## Popup (popup.js)

```javascript
document.getElementById('btn').addEventListener('click', async () => {
  // Get current tab
  const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });

  // Execute script in tab
  await chrome.scripting.executeScript({
    target: { tabId: tab.id },
    func: () => {
      document.body.style.backgroundColor = 'lightblue';
    },
  });

  // Send message to content script
  chrome.tabs.sendMessage(tab.id, { action: 'highlight' });
});

// Storage
chrome.storage.local.get(['count'], (result) => {
  console.log('Count:', result.count);
});

chrome.storage.local.set({ count: 42 });
```

## Content Script (content.js)

```javascript
// Runs in the context of web pages

// Listen for messages
chrome.runtime.onMessage.addListener((message, sender, sendResponse) => {
  if (message.action === 'highlight') {
    highlightText();
    sendResponse({ success: true });
  }
  return true; // Keep channel open for async
});

function highlightText() {
  const selection = window.getSelection();
  if (selection.rangeCount > 0) {
    const range = selection.getRangeAt(0);
    const highlight = document.createElement('span');
    highlight.style.backgroundColor = 'yellow';
    range.surroundContents(highlight);
  }
}

// Modify page
document.querySelectorAll('a').forEach((link) => {
  link.style.color = 'purple';
});
```

## Background Service Worker

```javascript
// Runs in the background
chrome.runtime.onInstalled.addListener(() => {
  console.log('Extension installed');
});

// Context menu
chrome.contextMenus.create({
  id: 'myMenu',
  title: 'My Extension Action',
  contexts: ['selection'],
});

chrome.contextMenus.onClicked.addListener((info, tab) => {
  console.log('Selected text:', info.selectionText);
});
```

## Development

```bash
# Chrome: Load unpacked
# 1. Go to chrome://extensions
# 2. Enable Developer mode
# 3. Click "Load unpacked"
# 4. Select extension folder

# Firefox: Temporary add-on
# 1. Go to about:debugging
# 2. Click "Load Temporary Add-on"
# 3. Select manifest.json
```
