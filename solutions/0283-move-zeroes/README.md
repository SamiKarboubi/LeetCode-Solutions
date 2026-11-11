<h2><a href="https://leetcode.com/problems/move-zeroes/">Move Zeroes</a></h2>

<p>Given an integer array <code>nums</code>, move all <code>0</code>&#39;s to the end of it while maintaining the relative order of the non-zero elements.</p>

<p><strong>Note</strong> that you must do this in-place without making a copy of the array.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>
<pre><strong>Input:</strong> nums = [0,1,0,3,12]
<strong>Output:</strong> [1,3,12,0,0]
</pre><p><strong class="example">Example 2:</strong></p>
<pre><strong>Input:</strong> nums = [0]
<strong>Output:</strong> [0]
</pre>
<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= nums.length &lt;= 10<sup>4</sup></code></li>
	<li><code>-2<sup>31</sup> &lt;= nums[i] &lt;= 2<sup>31</sup> - 1</code></li>
</ul>

<p>&nbsp;</p>
<strong>Follow up:</strong> Could you minimize the total number of operations done?

## Approaches

- **swap-next-zero** (python3) - [swap-next-zero.py](swap-next-zero.py) - 2202 ms, 20.3 MB - Same forward scan that swaps each zero with the next non-zero element; 2193941157 is about twice as fast and avoids the extra len-1 bound, with similar memory.
- **two-pointers-partition** (python3) - [two-pointers-partition.py](two-pointers-partition.py) - 5 ms, 20.4 MB - Both use a write index to compact non-zero values in one linear pass; 2194115488 is faster (5 ms vs 7 ms), simpler, and has no separate zero-fill loop.
