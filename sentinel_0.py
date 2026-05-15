def read_stat(stat = '/proc/stat'):
    with open(stat, 'r') as file:
        line = file.readline()
    vals =[int(x) for x in line.split()[1::]]
    return {
        'user': vals[0],
        'system': vals[2],
        'idle': round(vals[3]/sum(vals)*100,2),
        'iowait': vals[4]
        }

def read_loadavg(loadavg='/proc/loadavg'):
    with open(loadavg, 'r')as file:
        line = file.readline().split()
    return {'1min': float(line[0]), '5min': float(line[1]), '15min': float(line[2])}


def read_meminfo(meminfo = '/proc/meminfo'):
    with open(meminfo, 'r') as file:
        lines = file.readlines()
    vals = {line.split(':')[0].strip(): int(line.split()[1]) for line in lines}

    return {
         'Total': vals['MemTotal'],
         'Free':  vals['MemFree'],
        'Available': vals['MemAvailable']
       }


def read_uptime(uptime = '/proc/uptime'):
    with open(uptime, 'r') as file:
        line = file.readline().split()
    return {f'{round(float(line[0])/86400, 0)} dias'}



def main():

    print('===++++++++++++++++++++++++ snapshot do sistema +++++++++++++++++++++++++===')
    print('============================================================================')      
    print(f'CPU: {read_stat()}')
    print('============================================================================')      
    print(f'load_average: {read_loadavg()}')
    print('============================================================================')      
    print(f'memory : {read_meminfo()}')
    print('============================================================================')      
    print(f'uptime : {read_uptime()}')
    print('============================================================================')      


main()

