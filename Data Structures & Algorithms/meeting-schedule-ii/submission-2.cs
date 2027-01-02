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
    public int MinMeetingRooms(List<Interval> intervals) {
        var mp = new SortedDictionary<int,int>();
        foreach(var interval in intervals){
            mp[interval.start] = mp.GetValueOrDefault(interval.start) + 1;
            mp[interval.end] = mp.GetValueOrDefault(interval.end) - 1;  
        }
        int prev = 0, res = 0;
        foreach (var kvp in mp){
            prev += kvp.Value;
            res = Math.Max(res, prev);
        }
        return res;
    }
}
