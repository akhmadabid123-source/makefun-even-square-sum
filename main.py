import glob

path = glob.glob('/input/*')[0]
tokens = open(path, 'rb').read().split()
# Parity from the last digit: odd tokens (even 1,000-digit ones) never
# pay for int conversion; even tokens square exactly as big ints.
total = sum(int(t) ** 2 for t in tokens if t[-1] in b'02468')
open('/output/' + path[7:-3] + '.out', 'w').write(str(total) + '\n')
