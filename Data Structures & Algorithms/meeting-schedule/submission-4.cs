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

public class Solution {
    public bool CanAttendMeetings(List<Interval> intervals) {
        intervals.Sort((a,b) => a.start.CompareTo(b.start));
        var maxComparer = Comparer<int>.Create((a, b) => b.CompareTo(a));
        var minHeap = new PriorityQueue<int,int>(maxComparer);
        foreach(var interval in intervals){
            if (minHeap.Count > 0 && minHeap.Peek() > interval.start)
                return false;
            minHeap.Enqueue(interval.end, interval.end);
        }
        return true;
    }
}
