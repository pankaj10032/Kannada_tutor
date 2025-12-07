// API Configuration
// Auto-detect backend port or use default
function getApiBase() {
    // If served from Flask (same origin), use relative path
    if (window.location.port === '' || window.location.pathname === '/') {
        return '/api';
    }
    // Try common backend ports
    const backendPorts = ['5000', '5001', '5002', '5003'];
    // Default to port 5000, can be overridden
    return `http://localhost:${localStorage.getItem('backendPort') || '5000'}/api`;
}

const API_BASE = getApiBase();

// Try to detect backend port on load
async function detectBackendPort() {
    const ports = ['5000', '5001', '5002', '5003'];
    for (const port of ports) {
        try {
            const response = await fetch(`http://localhost:${port}/api/health`, {
                method: 'GET',
                signal: AbortSignal.timeout(500)
            });
            if (response.ok) {
                localStorage.setItem('backendPort', port);
                console.log(`✅ Backend detected on port ${port}`);
                return port;
            }
        } catch (e) {
            // Try next port
        }
    }
    return null;
}

// Detect backend on page load
detectBackendPort();

// Global State
let currentView = 'recommendations';
let currentDifficulty = 'all';
let recommendations = [];
let problems = [];
let selectedConcept = null;
let selectedProblem = null;
let mediaRecorder = null;
let audioChunks = [];

// Initialize
document.addEventListener('DOMContentLoaded', async () => {
    await detectBackendPort();
    checkBackendConnection();
    loadRecommendations();
});

// Check Backend Connection
async function checkBackendConnection() {
    try {
        const response = await fetch(`${API_BASE}/health`);
        if (response.ok) {
            console.log('✅ Backend connected');
        } else {
            console.error('❌ Backend connection failed');
            showError('ಬ್ಯಾಕೆಂಡ್ ಸಂಪರ್ಕವನ್ನು ಸ್ಥಾಪಿಸಲು ಸಾಧ್ಯವಾಗಲಿಲ್ಲ');
        }
    } catch (error) {
        console.error('Backend connection error:', error);
        showError('ಬ್ಯಾಕೆಂಡ್ ಸಂಪರ್ಕವನ್ನು ಸ್ಥಾಪಿಸಲು ಸಾಧ್ಯವಾಗಲಿಲ್ಲ. ಪೋರ್ಟ್ ಸರಿಯಾಗಿದೆಯೇ ಎಂದು ಪರಿಶೀಲಿಸಿ.');
    }
}

// View Management
function showView(view) {
    // Hide all views
    document.querySelectorAll('.view').forEach(v => v.classList.add('hidden'));
    
    // Update nav buttons
    document.querySelectorAll('.nav-btn').forEach(btn => btn.classList.remove('active'));
    
    // Show selected view
    currentView = view;
    if (view === 'recommendations') {
        document.getElementById('recommendations-view').classList.remove('hidden');
        document.querySelectorAll('.nav-btn')[0].classList.add('active');
        if (recommendations.length === 0) loadRecommendations();
    } else if (view === 'problems') {
        document.getElementById('problems-view').classList.remove('hidden');
        document.querySelectorAll('.nav-btn')[1].classList.add('active');
        if (problems.length === 0) loadProblems();
    } else if (view === 'concept') {
        document.getElementById('concept-view').classList.remove('hidden');
    } else if (view === 'problem') {
        document.getElementById('problem-view').classList.remove('hidden');
    }
}

function goBack() {
    if (currentView === 'concept' || currentView === 'problem') {
        showView('recommendations');
    }
}

// Loading State
function showLoading() {
    document.getElementById('loading').classList.remove('hidden');
}

function hideLoading() {
    document.getElementById('loading').classList.add('hidden');
}

// Load Recommendations
async function loadRecommendations() {
    showLoading();
    try {
        const response = await fetch(`${API_BASE}/recommendations`);
        
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        const data = await response.json();
        recommendations = data.recommendations || [];
        
        if (recommendations.length === 0) {
            console.warn('No recommendations received, using fallback');
            // Use fallback recommendations
            recommendations = [
                {
                    id: "arrays",
                    name: "ಸರಣಿಗಳು (Arrays)",
                    description: "ಡೇಟಾ ರಚನೆಗಳ ಮೂಲಭೂತ ಪರಿಕಲ್ಪನೆ",
                    difficulty: "easy",
                    tags: ["data-structures"]
                },
                {
                    id: "strings",
                    name: "ಪದಗಳು (Strings)",
                    description: "ಪದಗಳೊಂದಿಗೆ ಕೆಲಸ ಮಾಡುವುದು",
                    difficulty: "easy",
                    tags: ["strings"]
                }
            ];
        }
        
        renderRecommendations();
    } catch (error) {
        console.error('Error loading recommendations:', error);
        // Show error but also try to render fallback
        showError('ಶಿಫಾರಸುಗಳನ್ನು ಲೋಡ್ ಮಾಡಲು ಸಾಧ್ಯವಾಗಲಿಲ್ಲ. ಮೂಲಭೂತ ವಿಷಯಗಳನ್ನು ತೋರಿಸಲಾಗುತ್ತಿದೆ...');
        
        // Use fallback recommendations
        recommendations = [
            {
                id: "arrays",
                name: "ಸರಣಿಗಳು (Arrays)",
                description: "ಡೇಟಾ ರಚನೆಗಳ ಮೂಲಭೂತ ಪರಿಕಲ್ಪನೆ",
                difficulty: "easy",
                tags: ["data-structures"]
            },
            {
                id: "strings",
                name: "ಪದಗಳು (Strings)",
                description: "ಪದಗಳೊಂದಿಗೆ ಕೆಲಸ ಮಾಡುವುದು",
                difficulty: "easy",
                tags: ["strings"]
            },
            {
                id: "linked_lists",
                name: "ಲಿಂಕ್ ಪಟ್ಟಿಗಳು (Linked Lists)",
                description: "ಡೈನಾಮಿಕ್ ಡೇಟಾ ರಚನೆ",
                difficulty: "medium",
                tags: ["data-structures"]
            },
            {
                id: "trees",
                name: "ಮರಗಳು (Trees)",
                description: "ಹೈರಾರ್ಕಿಕಲ್ ಡೇಟಾ ರಚನೆ",
                difficulty: "medium",
                tags: ["data-structures"]
            },
            {
                id: "graphs",
                name: "ಗ್ರಾಫ್ಗಳು (Graphs)",
                description: "ಸಂಕೀರ್ಣ ಡೇಟಾ ರಚನೆ",
                difficulty: "hard",
                tags: ["data-structures"]
            },
            {
                id: "dynamic_programming",
                name: "ಡೈನಾಮಿಕ್ ಪ್ರೋಗ್ರಾಮಿಂಗ್",
                description: "ಸಮಸ್ಯೆ ಪರಿಹಾರ ತಂತ್ರ",
                difficulty: "hard",
                tags: ["algorithms"]
            }
        ];
        renderRecommendations();
    } finally {
        hideLoading();
    }
}

function renderRecommendations() {
    const grid = document.getElementById('concepts-grid');
    grid.innerHTML = recommendations.map(concept => `
        <div class="concept-card" onclick="loadConcept('${concept.id}')">
            <div class="concept-card-header">
                <h3 class="concept-title">${concept.name || concept.name_kannada}</h3>
                <span class="difficulty-badge difficulty-${concept.difficulty}">
                    ${concept.difficulty === 'easy' ? 'ಸುಲಭ' : concept.difficulty === 'medium' ? 'ಮಧ್ಯಮ' : 'ಕಠಿಣ'}
                </span>
            </div>
            <p class="concept-description">${concept.description || ''}</p>
            ${concept.tags ? `<div class="concept-tags">${concept.tags.slice(0, 3).map(tag => `<span class="tag">${tag}</span>`).join('')}</div>` : ''}
        </div>
    `).join('');
}

// Load Concept Details
async function loadConcept(conceptId) {
    showLoading();
    try {
        console.log(`Loading concept: ${conceptId}`);
        const response = await fetch(`${API_BASE}/concept/${conceptId}`);
        
        if (!response.ok) {
            const errorData = await response.json().catch(() => ({}));
            throw new Error(errorData.error || `HTTP error! status: ${response.status}`);
        }
        
        const data = await response.json();
        
        // Check if we got an error in the response
        if (data.error) {
            throw new Error(data.error);
        }
        
        if (!data.concept) {
            throw new Error('Invalid response format: concept data missing');
        }
        
        selectedConcept = data;
        renderConceptDetail();
        showView('concept');
    } catch (error) {
        console.error('Error loading concept:', error);
        showError(`ವಿಷಯವನ್ನು ಲೋಡ್ ಮಾಡಲು ಸಾಧ್ಯವಾಗಲಿಲ್ಲ: ${error.message}`);
    } finally {
        hideLoading();
    }
}

function renderConceptDetail() {
    const content = document.getElementById('concept-content');
    const concept = selectedConcept.concept || {};
    
    content.innerHTML = `
        <h2 class="detail-title">${concept.name || concept.name_kannada || ''}</h2>
        
        ${selectedConcept.video_url ? `
            <div class="video-container">
                <video controls style="width: 100%; height: 100%; border-radius: 0.5rem;">
                    <source src="${selectedConcept.video_url}" type="video/mp4">
                    ನಿಮ್ಮ ಬ್ರೌಸರ್ ವೀಡಿಯೊವನ್ನು ಬೆಂಬಲಿಸುವುದಿಲ್ಲ.
                </video>
            </div>
        ` : `
            <div class="video-container">
                <div class="video-placeholder">
                    <p>ವೀಡಿಯೊ ಲೋಡ್ ಆಗುತ್ತಿದೆ...</p>
                    <p style="font-size: 0.875rem; margin-top: 0.5rem;">ವೀಡಿಯೊ ಉತ್ಪಾದನೆ ಪ್ರಕ್ರಿಯೆಯಲ್ಲಿದೆ</p>
                </div>
            </div>
        `}
        
        <div class="detail-section">
            <h3 class="section-title">ವಿವರಣೆ</h3>
            <div class="detail-text">${concept.explanation || concept.description || concept.ai_explanation || 'ವಿವರಣೆ ಲಭ್ಯವಿಲ್ಲ'}</div>
        </div>
        
        ${selectedConcept.problems && selectedConcept.problems.length > 0 ? `
            <div class="detail-section practice-problems">
                <h3 class="section-title">ಅಭ್ಯಾಸ ಸಮಸ್ಯೆಗಳು (${selectedConcept.problems.length})</h3>
                <div class="practice-grid">
                    ${selectedConcept.problems.map(problem => `
                        <div class="practice-card" onclick="loadProblem(${problem.id})">
                            <h4 class="problem-title">${problem.title}</h4>
                            <p class="problem-description">${problem.description || ''}</p>
                            <span class="difficulty-badge difficulty-${problem.difficulty}">
                                ${problem.difficulty === 'easy' ? 'ಸುಲಭ' : problem.difficulty === 'medium' ? 'ಮಧ್ಯಮ' : 'ಕಠಿಣ'}
                            </span>
                        </div>
                    `).join('')}
                </div>
            </div>
        ` : ''}
    `;
}

// Load Problems
async function loadProblems(difficulty = 'all') {
    showLoading();
    currentDifficulty = difficulty;
    try {
        const response = await fetch(`${API_BASE}/problems?difficulty=${difficulty}&per_page=400`);
        const data = await response.json();
        problems = data.problems || [];
        renderProblems();
    } catch (error) {
        console.error('Error loading problems:', error);
        showError('ಸಮಸ್ಯೆಗಳನ್ನು ಲೋಡ್ ಮಾಡಲು ಸಾಧ್ಯವಾಗಲಿಲ್ಲ');
    } finally {
        hideLoading();
    }
}

function filterProblems(difficulty) {
    currentDifficulty = difficulty;
    document.querySelectorAll('.filter-btn').forEach(btn => btn.classList.remove('active'));
    event.target.classList.add('active');
    loadProblems(difficulty);
}

function searchProblems() {
    const searchTerm = document.getElementById('search-input').value.toLowerCase();
    const filtered = problems.filter(p => 
        (p.title && p.title.toLowerCase().includes(searchTerm)) ||
        (p.title_en && p.title_en.toLowerCase().includes(searchTerm)) ||
        (p.description && p.description.toLowerCase().includes(searchTerm))
    );
    renderProblems(filtered);
}

function renderProblems(problemsToRender = problems) {
    const grid = document.getElementById('problems-grid');
    if (problemsToRender.length === 0) {
        grid.innerHTML = '<p style="text-align: center; color: var(--text-light); padding: 2rem;">ಸಮಸ್ಯೆಗಳು ಕಂಡುಬಂದಿಲ್ಲ</p>';
        return;
    }
    
    grid.innerHTML = problemsToRender.map(problem => `
        <div class="problem-card ${problem.difficulty}" onclick="loadProblem(${problem.id})">
            <div style="display: flex; justify-content: space-between; align-items: start; margin-bottom: 0.5rem;">
                <h3 class="problem-title">${problem.title || problem.title_en}</h3>
                <span class="difficulty-badge difficulty-${problem.difficulty}">
                    ${problem.difficulty === 'easy' ? 'ಸುಲಭ' : problem.difficulty === 'medium' ? 'ಮಧ್ಯಮ' : 'ಕಠಿಣ'}
                </span>
            </div>
            <p class="problem-description">${problem.description || ''}</p>
            ${problem.concepts && problem.concepts.length > 0 ? `
                <div class="problem-concepts">
                    ${problem.concepts.slice(0, 2).map(concept => `<span class="tag">${concept}</span>`).join('')}
                </div>
            ` : ''}
        </div>
    `).join('');
}

// Load Problem Details
async function loadProblem(problemId) {
    // Show progress page immediately
    showProblemProgressPage();
    
    try {
        // Show progress: Starting
        updateProblemProgress(10, 'ಸಮಸ್ಯೆಯನ್ನು ಲೋಡ್ ಮಾಡಲಾಗುತ್ತಿದೆ...');
        await delay(300);
        
        // Show progress: Fetching problem
        updateProblemProgress(30, 'ಸಮಸ್ಯೆಯ ವಿವರಗಳನ್ನು ಪಡೆಯಲಾಗುತ್ತಿದೆ...');
        const problemResponse = await fetch(`${API_BASE}/problem/${problemId}`);
        
        // Show progress: Processing concepts
        updateProblemProgress(50, 'ಅಗತ್ಯವಾದ ವಿಷಯಗಳನ್ನು ಪಡೆಯಲಾಗುತ್ತಿದೆ...');
        await delay(300);
        
        // Show progress: Generating solutions
        updateProblemProgress(70, 'ಪರಿಹಾರಗಳನ್ನು ರಚಿಸಲಾಗುತ್ತಿದೆ...');
        await delay(500);
        
        const data = await problemResponse.json();
        
        // Show progress: Finalizing
        updateProblemProgress(90, 'ಸಿದ್ಧಪಡಿಸಲಾಗುತ್ತಿದೆ...');
        await delay(300);
        
        selectedProblem = data;
        
        // Complete
        updateProblemProgress(100, 'ಸಿದ್ಧವಾಗಿದೆ!');
        await delay(500);
        
        // Hide progress and show problem
        hideProblemProgressPage();
        renderProblemDetail();
        showView('problem');
    } catch (error) {
        console.error('Error loading problem:', error);
        hideProblemProgressPage();
        showError('ಸಮಸ್ಯೆಯನ್ನು ಲೋಡ್ ಮಾಡಲು ಸಾಧ್ಯವಾಗಲಿಲ್ಲ');
    }
}

// Helper function for delays
function delay(ms) {
    return new Promise(resolve => setTimeout(resolve, ms));
}

// Show problem progress page
function showProblemProgressPage() {
    const main = document.querySelector('.main');
    main.innerHTML = `
        <div class="container">
            <div class="problem-progress-container">
                <div class="progress-header">
                    <h2>ಸಮಸ್ಯೆಯನ್ನು ಲೋಡ್ ಮಾಡಲಾಗುತ್ತಿದೆ</h2>
                    <p class="progress-status">ಪ್ರಾರಂಭಿಸಲಾಗುತ್ತಿದೆ...</p>
                </div>
                <div class="progress-bar-container">
                    <div class="progress-bar">
                        <div class="progress-bar-fill" id="problem-progress-fill" style="width: 0%"></div>
                    </div>
                    <div class="progress-percentage" id="problem-progress-percentage">0%</div>
                </div>
                <div class="progress-steps">
                    <div class="progress-step" id="step-1">
                        <div class="step-icon">✓</div>
                        <div class="step-label">ಸಮಸ್ಯೆಯನ್ನು ಲೋಡ್ ಮಾಡಲಾಗುತ್ತಿದೆ</div>
                    </div>
                    <div class="progress-step" id="step-2">
                        <div class="step-icon">○</div>
                        <div class="step-label">ವಿಷಯಗಳನ್ನು ಪಡೆಯಲಾಗುತ್ತಿದೆ</div>
                    </div>
                    <div class="progress-step" id="step-3">
                        <div class="step-icon">○</div>
                        <div class="step-label">ಪರಿಹಾರಗಳನ್ನು ರಚಿಸಲಾಗುತ್ತಿದೆ</div>
                    </div>
                    <div class="progress-step" id="step-4">
                        <div class="step-icon">○</div>
                        <div class="step-label">ಸಿದ್ಧಪಡಿಸಲಾಗುತ್ತಿದೆ</div>
                    </div>
                </div>
            </div>
        </div>
    `;
}

// Update problem progress
function updateProblemProgress(percentage, status) {
    const fill = document.getElementById('problem-progress-fill');
    const percentText = document.getElementById('problem-progress-percentage');
    const statusText = document.querySelector('.progress-status');
    
    if (fill) {
        fill.style.width = `${percentage}%`;
    }
    if (percentText) {
        percentText.textContent = `${percentage}%`;
    }
    if (statusText) {
        statusText.textContent = status;
    }
    
    // Update step icons based on progress
    if (percentage >= 25) {
        updateStepIcon('step-1', true);
    }
    if (percentage >= 50) {
        updateStepIcon('step-2', true);
    }
    if (percentage >= 75) {
        updateStepIcon('step-3', true);
    }
    if (percentage >= 100) {
        updateStepIcon('step-4', true);
    }
}

// Update step icon
function updateStepIcon(stepId, completed) {
    const step = document.getElementById(stepId);
    if (step) {
        const icon = step.querySelector('.step-icon');
        if (icon) {
            if (completed) {
                icon.textContent = '✓';
                icon.classList.add('completed');
                step.classList.add('active');
            } else {
                icon.textContent = '○';
                icon.classList.remove('completed');
                step.classList.remove('active');
            }
        }
    }
}

// Hide problem progress page
function hideProblemProgressPage() {
    // Progress page will be replaced when renderProblemDetail() is called
}

function renderProblemDetail() {
    // Ensure problem view exists and is visible
    document.querySelectorAll('.view').forEach(v => v.classList.add('hidden'));
    
    let problemView = document.getElementById('problem-view');
    if (!problemView) {
        // Create problem view if it doesn't exist
        const main = document.querySelector('.main');
        const container = main.querySelector('.container');
        if (container) {
            container.innerHTML = `
                <div id="problem-view" class="view">
                    <button class="back-btn" onclick="goBack()">← ಹಿಂದೆ</button>
                    <div id="problem-content" class="problem-content"></div>
                </div>
            `;
        } else {
            main.innerHTML = `
                <div class="container">
                    <div id="problem-view" class="view">
                        <button class="back-btn" onclick="goBack()">← ಹಿಂದೆ</button>
                        <div id="problem-content" class="problem-content"></div>
                    </div>
                </div>
            `;
        }
        problemView = document.getElementById('problem-view');
    }
    
    problemView.classList.remove('hidden');
    const content = document.getElementById('problem-content');
    const problem = selectedProblem.problem || {};
    const solutions = selectedProblem.solutions || {};
    
    content.innerHTML = `
        <h2 class="detail-title">${problem.title || ''}</h2>
        
        <div class="detail-section">
            <h3 class="section-title">ವಿವರಣೆ</h3>
            <div class="detail-text">${problem.description || ''}</div>
        </div>
        
        ${selectedProblem.required_concepts && selectedProblem.required_concepts.length > 0 ? `
            <div class="detail-section">
                <h3 class="section-title">ಅಗತ್ಯವಾದ ವಿಷಯಗಳು</h3>
                <div class="required-concepts">
                    ${selectedProblem.required_concepts.map(concept => `
                        <a href="#" class="concept-link" onclick="loadConcept('${concept.id}'); return false;">
                            ${concept.name || concept.id}
                        </a>
                    `).join('')}
                </div>
            </div>
        ` : ''}
        
        ${solutions && Object.keys(solutions).length > 0 ? `
            <div class="detail-section">
                <h3 class="section-title">ಪರಿಹಾರಗಳು</h3>
                <div class="solutions-tabs">
                    <button class="solution-tab active" onclick="showSolution('brute_force')">ಬ್ರೂಟ್ ಫೋರ್ಸ್</button>
                    <button class="solution-tab" onclick="showSolution('medium')">ಮಧ್ಯಮ</button>
                    <button class="solution-tab" onclick="showSolution('optimal')">ಆಪ್ಟಿಮಲ್</button>
                </div>
                <div id="solution-content"></div>
            </div>
        ` : ''}
    `;
    
    // Show first solution by default
    if (solutions && Object.keys(solutions).length > 0) {
        showSolution('brute_force');
    }
}

function showSolution(type) {
    const solution = selectedProblem.solutions[type];
    if (!solution) return;
    
    // Update active tab
    document.querySelectorAll('.solution-tab').forEach(tab => {
        if (tab.textContent.includes(getSolutionTabName(type))) {
            tab.classList.add('active');
        } else {
            tab.classList.remove('active');
        }
    });
    
    const content = document.getElementById('solution-content');
    
    // Format the explanation text (handle markdown-like formatting)
    const formattedExplanation = formatSolutionText(solution.explanation || solution.description || '');
    
    content.innerHTML = `
        <div class="solution-content">
            <h3 class="solution-title">${solution.title || getSolutionTabName(type)}</h3>
            <div class="complexity-info">
                <span>ಸಮಯ ಸಂಕೀರ್ಣತೆ: <strong>${solution.time_complexity || 'N/A'}</strong></span>
                <span>ಸ್ಥಳ ಸಂಕೀರ್ಣತೆ: <strong>${solution.space_complexity || 'N/A'}</strong></span>
            </div>
            <div class="solution-explanation">${formattedExplanation}</div>
            ${solution.code ? `<div class="code-block-wrapper"><pre class="code-block"><code>${escapeHtml(solution.code)}</code></pre></div>` : ''}
        </div>
    `;
    
    // Apply syntax highlighting if possible
    highlightCode();
}

function getSolutionTabName(type) {
    const names = {
        'brute_force': 'ಬ್ರೂಟ್ ಫೋರ್ಸ್',
        'medium': 'ಮಧ್ಯಮ',
        'optimal': 'ಆಪ್ಟಿಮಲ್'
    };
    return names[type] || type;
}

function formatSolutionText(text) {
    if (!text) return '';
    
    // Replace markdown-style headers
    text = text.replace(/^###\s+(.+)$/gm, '<h4>$1</h4>');
    text = text.replace(/^##\s+(.+)$/gm, '<h3>$1</h3>');
    text = text.replace(/^#\s+(.+)$/gm, '<h2>$1</h2>');
    
    // Replace **bold** text
    text = text.replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>');
    
    // Replace *italic* text (but not bullet points)
    text = text.replace(/(?<!\*)\*([^*\n]+?)\*(?!\*)/g, '<em>$1</em>');
    
    // Replace code inline `code`
    text = text.replace(/`([^`\n]+)`/g, '<code class="inline-code">$1</code>');
    
    // Split into paragraphs first (double newlines)
    let paragraphs = text.split(/\n\s*\n/);
    
    // Process each paragraph
    paragraphs = paragraphs.map(para => {
        para = para.trim();
        if (!para) return '';
        
        // Handle lists
        const lines = para.split('\n');
        let result = [];
        let inList = false;
        let listType = null;
        let listItems = [];
        
        for (let line of lines) {
            line = line.trim();
            if (!line) continue;
            
            // Check for numbered list
            const numberedMatch = line.match(/^\d+\.\s+(.+)$/);
            if (numberedMatch) {
                if (!inList || listType !== 'ol') {
                    if (inList && listType === 'ul') {
                        result.push(`</${listType}>`);
                    }
                    result.push('<ol>');
                    inList = true;
                    listType = 'ol';
                }
                result.push(`<li>${numberedMatch[1]}</li>`);
                continue;
            }
            
            // Check for bullet list
            const bulletMatch = line.match(/^[-*]\s+(.+)$/);
            if (bulletMatch) {
                if (!inList || listType !== 'ul') {
                    if (inList && listType === 'ol') {
                        result.push(`</${listType}>`);
                    }
                    result.push('<ul>');
                    inList = true;
                    listType = 'ul';
                }
                result.push(`<li>${bulletMatch[1]}</li>`);
                continue;
            }
            
            // Not a list item, close list if open
            if (inList) {
                result.push(`</${listType}>`);
                inList = false;
                listType = null;
            }
            
            // Process regular line
            // If already an HTML tag, add as is
            if (line.match(/^<[h|p]/)) {
                result.push(line);
            } else {
                result.push(`<p>${line}</p>`);
            }
        }
        
        // Close any open list
        if (inList) {
            result.push(`</${listType}>`);
        }
        
        return result.join('');
    });
    
    text = paragraphs.join('');
    
    // Clean up multiple <br> tags (replace single newlines with <br> where appropriate)
    text = text.replace(/\n/g, '<br>');
    text = text.replace(/(<br>\s*){3,}/g, '<br><br>');
    
    return text;
}

function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

function highlightCode() {
    // Simple syntax highlighting for Python
    const codeBlocks = document.querySelectorAll('.code-block code');
    codeBlocks.forEach(block => {
        let code = block.textContent;
        
        // Python keyword highlighting
        const keywords = ['def', 'class', 'if', 'elif', 'else', 'for', 'while', 'return', 'import', 'from', 'as', 'try', 'except', 'finally', 'with', 'pass', 'break', 'continue', 'yield', 'lambda', 'True', 'False', 'None', 'and', 'or', 'not', 'in', 'is'];
        
        keywords.forEach(keyword => {
            const regex = new RegExp(`\\b${keyword}\\b`, 'g');
            code = code.replace(regex, `<span class="keyword">${keyword}</span>`);
        });
        
        // String highlighting (handle both single and double quotes)
        code = code.replace(/(["'])(?:(?=(\\?))\2.)*?\1/g, '<span class="string">$&</span>');
        
        // Comment highlighting
        code = code.replace(/#.*$/gm, '<span class="comment">$&</span>');
        
        // Function name highlighting
        code = code.replace(/\b([a-zA-Z_][a-zA-Z0-9_]*)\s*(?=\()/g, '<span class="function">$1</span>');
        
        block.innerHTML = code;
    });
}

// Chat Functions
function toggleChat() {
    const chatWindow = document.getElementById('chat-window');
    chatWindow.classList.toggle('hidden');
}

async function sendTextMessage() {
    const input = document.getElementById('chat-text-input');
    const message = input.value.trim();
    if (!message) return;
    
    // Add user message
    addChatMessage('user', message);
    input.value = '';
    
    // Show loading
    const loadingId = addChatMessage('assistant', 'ಪ್ರಕ್ರಿಯೆಗೊಳಿಸುತ್ತಿದೆ...');
    
    try {
        const response = await fetch(`${API_BASE}/chat/text`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                message: message,
                context: 'learning'
            })
        });
        
        const data = await response.json();
        removeChatMessage(loadingId);
        addChatMessage('assistant', data.response?.text || data.response || 'ಪ್ರತಿಕ್ರಿಯೆ ಪಡೆಯಲು ಸಾಧ್ಯವಾಗಲಿಲ್ಲ');
    } catch (error) {
        console.error('Chat error:', error);
        removeChatMessage(loadingId);
        addChatMessage('error', 'ದೋಷ: ಸಂದೇಶವನ್ನು ಕಳುಹಿಸಲು ಸಾಧ್ಯವಾಗಲಿಲ್ಲ');
    }
}

function handleChatKeyPress(event) {
    if (event.key === 'Enter') {
        sendTextMessage();
    }
}

function addChatMessage(type, text) {
    const messages = document.getElementById('chat-messages');
    const messageId = 'msg-' + Date.now();
    const messageDiv = document.createElement('div');
    messageDiv.id = messageId;
    messageDiv.className = `chat-message ${type}`;
    messageDiv.textContent = text;
    messages.appendChild(messageDiv);
    messages.scrollTop = messages.scrollHeight;
    return messageId;
}

function removeChatMessage(messageId) {
    const message = document.getElementById(messageId);
    if (message) message.remove();
}

// Audio Recording
async function toggleRecording() {
    const recordBtn = document.getElementById('record-btn');
    const recordText = document.getElementById('record-text');
    
    if (!mediaRecorder || mediaRecorder.state === 'inactive') {
        // Start recording
        try {
            const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
            mediaRecorder = new MediaRecorder(stream);
            audioChunks = [];
            
            mediaRecorder.ondataavailable = (event) => {
                if (event.data.size > 0) {
                    audioChunks.push(event.data);
                }
            };
            
            mediaRecorder.onstop = async () => {
                const audioBlob = new Blob(audioChunks, { type: 'audio/wav' });
                await sendAudioMessage(audioBlob);
                stream.getTracks().forEach(track => track.stop());
            };
            
            mediaRecorder.start();
            recordBtn.classList.add('recording');
            recordText.textContent = 'ನಿಲ್ಲಿಸಿ';
        } catch (error) {
            console.error('Recording error:', error);
            alert('ಮೈಕ್ರೋಫೋನ್ ಪ್ರವೇಶವನ್ನು ಪಡೆಯಲು ಸಾಧ್ಯವಾಗಲಿಲ್ಲ');
        }
    } else {
        // Stop recording
        mediaRecorder.stop();
        recordBtn.classList.remove('recording');
        recordText.textContent = 'ರೆಕಾರ್ಡ್ ಪ್ರಾರಂಭಿಸಿ';
    }
}

async function sendAudioMessage(audioBlob) {
    addChatMessage('user', 'ಆಡಿಯೊ ಸಂದೇಶ');
    
    const loadingId = addChatMessage('assistant', 'ಪ್ರಕ್ರಿಯೆಗೊಳಿಸುತ್ತಿದೆ...');
    
    try {
        const formData = new FormData();
        formData.append('audio', audioBlob, 'audio.wav');
        formData.append('context', 'learning');
        
        const response = await fetch(`${API_BASE}/chat/audio`, {
            method: 'POST',
            body: formData
        });
        
        const data = await response.json();
        removeChatMessage(loadingId);
        
        if (data.transcript) {
            addChatMessage('user', data.transcript);
        }
        addChatMessage('assistant', data.response?.text || data.response || 'ಪ್ರತಿಕ್ರಿಯೆ ಪಡೆಯಲು ಸಾಧ್ಯವಾಗಲಿಲ್ಲ');
    } catch (error) {
        console.error('Audio chat error:', error);
        removeChatMessage(loadingId);
        addChatMessage('error', 'ದೋಷ: ಆಡಿಯೊ ಸಂದೇಶವನ್ನು ಕಳುಹಿಸಲು ಸಾಧ್ಯವಾಗಲಿಲ್ಲ');
    }
}

// Utility Functions
function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

function showError(message) {
    alert(message);
}

// Make functions globally available
window.showView = showView;
window.goBack = goBack;
window.loadConcept = loadConcept;
window.loadProblem = loadProblem;
window.filterProblems = filterProblems;
window.searchProblems = searchProblems;
window.showSolution = showSolution;
window.formatSolutionText = formatSolutionText;
window.escapeHtml = escapeHtml;
window.highlightCode = highlightCode;
window.toggleChat = toggleChat;
window.sendTextMessage = sendTextMessage;
window.handleChatKeyPress = handleChatKeyPress;
window.toggleRecording = toggleRecording;

