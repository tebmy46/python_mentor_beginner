time = int(input())

hour = time // 3600
remaining = time % 3600
minutes = remaining // 60
seconds = remaining % 60
print(f"{hour:02d}:{minutes:02d}:{seconds:02d}")