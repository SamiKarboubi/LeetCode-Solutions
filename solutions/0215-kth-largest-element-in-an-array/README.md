<h2><a href="https://leetcode.com/problems/kth-largest-element-in-an-array/">Kth Largest Element in an Array</a></h2>

<p>Given an integer array <code>nums</code> and an integer <code>k</code>, return <em>the</em> <code>k<sup>th</sup></code> <em>largest element in the array</em>.</p>

<p>Note that it is the <code>k<sup>th</sup></code> largest element in the sorted order, not the <code>k<sup>th</sup></code> distinct element.</p>

<p>Can you solve it without sorting?</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>
<pre><strong>Input:</strong> nums = [3,2,1,5,6,4], k = 2
<strong>Output:</strong> 5
</pre><p><strong class="example">Example 2:</strong></p>
<pre><strong>Input:</strong> nums = [3,2,3,1,2,4,5,5,6], k = 4
<strong>Output:</strong> 4
</pre>
<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= k &lt;= nums.length &lt;= 10<sup>5</sup></code></li>
	<li><code>-10<sup>4</sup> &lt;= nums[i] &lt;= 10<sup>4</sup></code></li>
</ul>


## Approaches

- **max-heap-extraction** (python3) - [max-heap-extraction.py](max-heap-extraction.py) - 663 ms, 31 MB - Both build a max-heap and extract k-1 times with near-identical runtime; 1952137573 is clearer with named helpers and a readable sift-down.
- **min-heap-size-k** (python3) - [min-heap-size-k.py](min-heap-size-k.py) - 409 ms, 30.9 MB - Runtimes differ by only about 14ms, within noise, and 1952146033 has consistent English names while 1952145447 mixes French names and has stray whitespace.
