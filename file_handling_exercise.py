fh = open('mbox-short.txt', 'r')
#X-DSPAM-Confidence:    0.8475
#Count these lines and extract the floating point values from each of the lines and compute the average of those values and produce an output as shown below. Do not use the sum() function or a variable named sum in your solution.
total= 0
lines = 0
for line in fh:
    if line.startswith('X-DSPAM-Confidence:'):
        lines += 1
        total += float(line.split(':')[1].strip())
print('X-DSPAM-Confidence:', total / lines)
fh.close()