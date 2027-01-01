
const scannedLinks = new WeakMap();

async function analyseLink(link) {
    const url = link.href;

    if (!url.startsWith("http://") &&
        !url.startsWith("https://")) {
        return null;
    }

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

    const validResults = results.filter(
        result => result !== null
    );

    return {
        total: validResults.length,
        high: validResults.filter(
            r => r.risk === "High Risk"
        ).length,
        suspicious: validResults.filter(
            r => r.risk === "Suspicious"
        ).length,
        low: validResults.filter(
            r => r.risk === "Low Risk"
        ).length
    };
}

// Automatically scan existing links
scanLinks();

// Detect links added dynamically
const observer = new MutationObserver(mutations => {

    for (const mutation of mutations) {

        if (mutation.type === "attributes") {
            if (mutation.target.matches("a[href]")) {
                analyseLink(mutation.target);
            }
        }

        for (const node of mutation.addedNodes) {

            if (node.nodeType !== Node.ELEMENT_NODE) {
                continue;
            }

            if (node.matches("a[href]")) {
                analyseLink(node);
            }

            node.querySelectorAll("a[href]").forEach(link => {
                analyseLink(link);
            });
        }
    }
});

observer.observe(document.body, {
    childList: true,
    subtree: true,
    attributes: true,
    attributeFilter: ["href"]
});

// Listen for manual scans from popup
chrome.runtime.onMessage.addListener(
    (message, sender, sendResponse) => {

        if (message.action === "SCAN_PAGE") {
            scanLinks().then(summary => {
                sendResponse({
                    success: true,
                    ...summary
                });
            });

            return true;
        }
    }
);
