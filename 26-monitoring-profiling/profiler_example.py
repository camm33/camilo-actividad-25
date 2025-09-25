# Simple cProfile example to generate a profiling report
import cProfile, pstats, io
def busy(n=1000000):
    s = 0
    for i in range(n):
        s += (i%5)
    return s
pr = cProfile.Profile()
pr.enable()
busy(2000000)
pr.disable()
s = io.StringIO()
ps = pstats.Stats(pr, stream=s).sort_stats('cumtime')
ps.print_stats(20)
print(s.getvalue())
