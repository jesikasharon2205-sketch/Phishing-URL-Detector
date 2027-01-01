
const API_URL = "http://127.0.0.1:5000/api/analyse";

chrome.runtime.onMessage.addListener((message, sender, sendResponse) => {
    if (message.action === "ANALYSE_URL") {

        fetch(API_URL, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                url: message.url
            })
        })
        .then(response => {
            if (!response.ok) {
                throw new Error("API request failed");
            }
            return response.json();
        })
        .then(result => {
            sendResponse({
                success: true,
                result: result
            });
        })
        .catch(error => {
            sendResponse({
                success: false,
                error: error.message
            });
        });

        return true;
    }
});
