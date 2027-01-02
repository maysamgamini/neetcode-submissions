public class Solution {
    public int EraseOverlapIntervals(int[][] intervals) {
        Array.Sort(intervals, (a, b) => a[0].CompareTo(b[0]));
        var maxComparer = Comparer<int>.Create((a, b) => b.CompareTo(a));
        var maxHeap = new PriorityQueue<int,int>(maxComparer);
        int counter = 0;
        foreach(var interval in intervals){
            int min = interval[1];
            //Console.WriteLine($"min-{min}");
            if (maxHeap.Count > 0 && maxHeap.Peek() > interval[0])
            {
                var dq = maxHeap.Dequeue();
                //Console.WriteLine($"dq-{dq} ,min-{min}");
                min = Math.Min(dq,interval[1]);
                counter += 1;
            }
            maxHeap.Enqueue(min,min);
        }
        return counter;
    }
}
