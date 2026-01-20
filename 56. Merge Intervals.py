def merge_in(intervals):
    intervals.sort()
    merge = [intervals[0]]
    for i in range(1, len(intervals)):
        if intervals[i][0] <= merge[-1][1]:  # overlap condition
            merge[-1][1] = max(merge[-1][1], intervals[i][1])  # merge ranges
        else:
            merge.append(intervals[i])

    print(merge)


intervals = [[4,7],[1,4]]
merge_in(intervals)