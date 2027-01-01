
const scanButton = document.getElementById("scanButton");
const statusText = document.getElementById("statusText");

scanButton.addEventListener("click", async () => {
    statusText.textContent = "Scanning webpage links...";
    scanButton.disabled = true;
    scanButton.textContent = "Scanning...";

    try {
        const [tab] = await chrome.tabs.query({
            active: true,
            currentWindow: true
        });

        if (!tab || !tab.id) {
            throw new Error("No active tab found.");
        }

        const response = await chrome.tabs.sendMessage(
            tab.id,
            { action: "SCAN_PAGE" }
        );

        if (!response || !response.success) {
            throw new Error("Could not scan this page.");
        }

        statusText.textContent =
            `Scan complete! Found ${response.total} links. ` +
            `High Risk: ${response.high}, ` +
            `Suspicious: ${response.suspicious}, ` +
            `Low Risk: ${response.low}.`;

    } catch (error) {
        statusText.textContent =
            "Unable to scan this page. Try refreshing the webpage.";

    } finally {
        scanButton.disabled = false;
        scanButton.textContent = "Scan Current Page";
    }
});
