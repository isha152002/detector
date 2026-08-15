* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    font-family: 'Segoe UI', sans-serif;
    background: #f0f2f5;
    display: flex;
    justify-content: center;
    align-items: center;
    min-height: 100vh;
}

.container {
    background: white;
    padding: 40px;
    border-radius: 12px;
    box-shadow: 0 4px 20px rgba(0,0,0,0.1);
    width: 100%;
    max-width: 680px;
}

h1 {
    font-size: 1.8rem;
    color: #1a1a2e;
    margin-bottom: 8px;
}

.subtitle {
    color: #666;
    margin-bottom: 24px;
    font-size: 0.95rem;
}

textarea {
    width: 100%;
    height: 200px;
    padding: 14px;
    border: 1px solid #ddd;
    border-radius: 8px;
    font-size: 0.95rem;
    resize: vertical;
    outline: none;
    font-family: inherit;
}

textarea:focus {
    border-color: #4f46e5;
}

button {
    margin-top: 16px;
    width: 100%;
    padding: 14px;
    background: #4f46e5;
    color: white;
    border: none;
    border-radius: 8px;
    font-size: 1rem;
    cursor: pointer;
}

button:hover {
    background: #4338ca;
}

button:disabled {
    background: #a5b4fc;
    cursor: not-allowed;
}

.result {
    margin-top: 24px;
    padding: 20px;
    border-radius: 8px;
    text-align: center;
}

.label {
    font-size: 1.4rem;
    font-weight: 700;
    margin-bottom: 8px;
}

.details {
    font-size: 0.9rem;
    color: #555;
}

.ai {
    background: #fef2f2;
    border: 1px solid #fca5a5;
}

.ai .label {
    color: #dc2626;
}

.human {
    background: #f0fdf4;
    border: 1px solid #86efac;
}

.human .label {
    color: #16a34a;
}

.error {
    margin-top: 16px;
    padding: 14px;
    background: #fff7ed;
    border: 1px solid #fdba74;
    border-radius: 8px;
    color: #c2410c;
    font-size: 0.9rem;
}

.hidden {
    display: none;
}