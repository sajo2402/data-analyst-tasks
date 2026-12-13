"""Generate a salary slip and calculate required denomination counts."""
# The tax rule applies only when gross salary exceeds the threshold.
basic = float(input())
hra = 0.20 * basic
da = 0.10 * basic
gross = basic + hra + da
pf = 0.12 * basic
tax = 0.05 * gross if gross > 30000 else 0
net = gross - pf - tax
print(f"Basic: {basic:.0f}")
print(f"HRA {hra:.0f} | DA {da:.0f} | Gross {gross:.0f}")
print(f"PF {pf:.0f} | Tax {tax:.0f}")
print(f"Net Salary: {net:.0f}")
net_rupees = int(net)
notes_500 = net_rupees // 500
left = net_rupees % 500
notes_100 = left // 100
left = left % 100
print(f"500-notes: {notes_500} | 100-notes: {notes_100} | Left: {left}")
