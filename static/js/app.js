
document.addEventListener('DOMContentLoaded', function (){
    loadQuickStats();
    setInterval(loadQuickStats, 2000)
})


async function loadQuickStats() {
    try {
        const response = await fetch("/api/quick-stats");
        const data = await response.json();
        document.getElementById('cpuQuick').textContent = data.cpu + "%"
        document.getElementById('ramQuick').textContent = data.ram + "%"
        document.getElementById('diskQuick').textContent = data.disk + "%"

    } catch (e) {
        console.error('Error loading Quick stats', e);
    }
}

function switchView(view){
    const commandsView = document.getElementById('commandsView');
    const liveView = document.getElementById('liveView');
    const btncommands = document.getElementById('btnCommands');
    const btnLive = document.getElementById('btnLive');

    if (view === 'live') {
        commandsView.style.display = 'none';
        liveView.style.display = 'block';
        btnLive.classList.add('active');
        btncommands.classList.remove('active');
    } else {
       commandsView.style.display = 'block';
        liveView.style.display = 'none';
        btnLive.classList.remove('active');
        btncommands.classList.add('active');
    }

}
