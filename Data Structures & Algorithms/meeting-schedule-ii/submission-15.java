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
       List<TaggedTime> tts = new ArrayList<>();
       for (Interval interval : intervals) {
            tts.add(new TaggedTime(interval.start, 1));
            tts.add(new TaggedTime(interval.end, 0));
       }
       Collections.sort(tts, (tt1, tt2) -> {
            if (tt1.intervalTime == tt2.intervalTime) {
                return tt1.tag - tt2.tag;
            } else {
                return tt1.intervalTime - tt2.intervalTime;
            }
        });
       int runningCount = 0;
       int maxCount = 0;
       for (TaggedTime tt : tts) {
            if (tt.tag == 1)
                runningCount++;
            else
                runningCount--;
            maxCount = Math.max(maxCount, runningCount);
       }
       return maxCount;
    }

    private class TaggedTime {
        int intervalTime;
        int tag;

        private TaggedTime(int intervalTime, int tag) {
            this.tag = tag;
            this.intervalTime = intervalTime;
        }
    }
}
