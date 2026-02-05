document.getElementById('generateBtn').addEventListener('click', async () => {
    const code = document.getElementById('codeInput').value;
    const btn = document.getElementById('generateBtn');
    const placeholder = document.getElementById('placeholder');
    const feed = document.getElementById('comicFeed');
    const panelsArea = document.getElementById('panelsArea');

    // Loading State
    const originalBtnHTML = btn.innerHTML;
    btn.innerHTML = '<span>COOKING... 🍳</span>';
    btn.disabled = true;

    try {
        const response = await fetch('/generate', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ code })
        });

        const data = await response.json();

        if (data.error) {
            alert("Error: " + data.error);
            return;
        }

        // Reset UI
        panelsArea.innerHTML = '';
        placeholder.classList.add('hidden');
        feed.classList.remove('hidden');

        // Render Panels
        data.steps.forEach((step, index) => {
            const isLast = index === data.steps.length - 1;
            const panel = createPanel(step, isLast);
            panelsArea.appendChild(panel);
        });
        
        lucide.createIcons();

    } catch (err) {
        console.error(err);
        alert("Could not connect to server.");
    } finally {
        btn.innerHTML = originalBtnHTML;
        btn.disabled = false;
        lucide.createIcons();
    }
});

function createPanel(step, isLast) {
    const container = document.createElement('div');
    container.className = 'comic-panel-container w-full flex flex-col items-center';
    
    // Indentation based on depth (Simpler for comic view, maybe just small shift)
    const indent = step.depth * 30; 
    container.style.paddingLeft = `${indent}px`;

    // Handle structural nodes
    if (step.type === 'BRANCH_END' || step.type === 'LOOP_END') {
        const line = document.createElement('div');
        // Messy return line
        line.innerHTML = `
            <div class="w-full h-10 flex justify-center opacity-50">
                <div class="w-1 bg-[#2c1e12] h-full rounded-full transform -rotate-1"></div>
            </div>`;
        return line;
    }

    if (step.type === 'BRANCH_START') { 
        container.innerHTML = `
            <div class="w-full flex justify-center py-2 relative z-10">
                <span class="branch-label shadow-md">${step.label}</span>
            </div>
            <div class="w-1 h-6 bg-[#2c1e12] mb-2 mx-auto rounded-full"></div>
        `;
        return container;
    }

    // Styles based on type
    let boxClass = 'comic-box';
    if (step.type === 'START') boxClass += ' start';
    if (step.type === 'END') boxClass += ' end';
    if (step.type === 'DECISION') boxClass += ' decision';
    if (step.type === 'LOOP_START') boxClass += ' loop';
    if (step.type === 'IO') boxClass += ' io';

    // HTML Content
    container.innerHTML = `
        <div class="${boxClass}">
            <div class="mb-2">
                <h3 class="comic-title">${step.label}</h3>
            </div>
            
            <p class="comic-desc">${step.explanation}</p>
            
            ${step.code_snippet ? 
                `<div class="mt-3 text-right">
                    <span class="tech-tag">${step.code_snippet}</span>
                </div>` : ''
            }
        </div>
        ${!isLast ? `
        <div class="arrow-connector">
            <div class="arrow-line"></div>
        </div>` : ''}
    `;

    return container;
}