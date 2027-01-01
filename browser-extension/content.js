
const scannedLinks = new WeakMap();

async function analyseLink(link) {
    const url = link.href;

    if (!url.startsWith("http://") &&
        !url.startsWith("https://")) {
        return null;
    }

    // Reuse the result if this link has already been analysed
    const cached = scannedLinks.get(link);

    if (cached && cached.url === url) {
        return cached.result;
    }

    try {
        const response = await chrome.runtime.sendMessage({
            action: "ANALYSE_URL",
            url: url
        });

        if (!response || !response.success) {
            return null;
        }

        const result = response.result;

        scannedLinks.set(link, {
            url: url,
            result: result
        });

        if (result.risk === "High Risk") {
            link.style.outline = "3px solid red";
            link.title = "High Risk URL - Be careful!";
        } else if (result.risk === "Suspicious") {
            link.style.outline = "3px solid orange";
            link.title = "Suspicious URL";
        } else {
            link.style.outline = "2px solid green";
            link.title = "Low Risk URL pattern";
        }

        return result;

    } catch (error) {
        console.error("Link analysis error:", error);
        return null;
    }
}

async function scanLinks() {
    const links = Array.from(
        document.querySelectorAll("a[href]")
    );

    const results = await Promise.all(
        links.map(link => analyseLink(link))
    );

    const validResults = results.filter(result => result !== null);

    return {
        total: validResults.length,
        high: validResults.filter(r => r.risk === "High Risk").length,
        suspicious: validResults.filter(r => r.risk === "Suspicious").length,
        low: validResults.filter(r => r.risk === "Low Risk").length
    };
}

// Automatically scan links when the page loads
scanLinks();

// Listen for manual scans from the popup
chrome.runtime.onMessage.addListener((message, sender, sendResponse) => {
    if (message.action === "SCAN_PAGE") {
        scanLinks().then(summary => {
            sendResponse({
                success: true,
                ...summary
            });
        });

        return true;
    }
});
