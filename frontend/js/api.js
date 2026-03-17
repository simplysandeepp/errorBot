// API service to communicate with FastAPI backend
const API_BASE_URL = 'http://localhost:8000';

async function analyzeCode(code, question) {
    try {
        const response = await fetch(`${API_BASE_URL}/analyze-code`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ code, question }),
        });
        
        if (!response.ok) {
            throw new Error('Analysis failed');
        }
        
        return await response.json();
    } catch (error) {
        console.error('Error in analyzeCode:', error);
        throw error;
    }
}
