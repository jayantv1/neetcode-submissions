/**
 * Definition of Interval:
 * public class Interval {
 *     public int start, end;
 *     public Interval(int start, int end) {
 *         this.start = start;
 *         this.end = end;
 *     }
 * }
 */

class Solution {
    public int minMeetingRooms(List<Interval> intervals) {
        if (intervals.size() == 0)
            return 0;
        List<Integer> starts = new ArrayList<>();
        List<Integer> ends = new ArrayList<>();
        for (Interval interval : intervals) {
            starts.add(interval.start);
            ends.add(interval.end);
        }
        Collections.sort(starts);
        Collections.sort(ends);
        int startCount = 0;
        int endCount = 0;
        int runningCount = 0;
        int maxCount = 0;
        while (startCount<intervals.size()) {
            if (starts.get(startCount) < ends.get(endCount)) {
                startCount++;
                runningCount++;
            } else {
                endCount++;
                runningCount--;
            }
            maxCount = Math.max(maxCount, runningCount);
        }
        return maxCount;
    }
}
