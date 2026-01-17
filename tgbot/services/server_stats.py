import operator
from datetime import datetime

import psutil


async def stats():
    memory = psutil.virtual_memory()
    disk = psutil.disk_usage('/')
    boottime = datetime.fromtimestamp(psutil.boot_time())
    now = datetime.now()

    time_diff = f"Online: %.1f Horas" % (((now - boottime).total_seconds()) / 3600)
    mem_total = f"Memória total: %.2f GB " % (memory.total / 1000000000)
    mem_available = f"Memória disponível: %.2f GB" % (memory.available / 1000000000)
    mem_use_perc = f"Memória utilizada: {memory.percent}%"
    disk_used = f"Uso do disco: {disk.percent}%"

    pids = psutil.pids()
    pidsreply = ''
    procs = {}

    for pid in pids:
        p = psutil.Process(pid)
        pmem = p.memory_percent()
        if pmem > 0.5:
            if p.name() in procs:
                procs[p.name()] += pmem
            else:
                procs[p.name()] = pmem

    sortedprocs = sorted(procs.items(), key=operator.itemgetter(1), reverse=True)

    for proc in sortedprocs:
        pidsreply += proc[0] + " " + ("%.2f" % proc[1]) + " %\n"

    reply = f"""💻 Recursos do servidor:
🕛 {time_diff}
💭 {mem_total}
💭 {mem_available}
💭 {mem_use_perc}
💾 {disk_used}

🏭 Processos em execução:
{pidsreply}"""

    return reply
