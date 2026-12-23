from DataStructure import RingBuffer

# Test 1: FIFO order
q = RingBuffer(3)
q.enqueue(1)
q.enqueue(2)
q.enqueue(3)
assert q.dequeue() == 1
assert q.dequeue() == 2
assert q.dequeue() == 3
print("Test 1 FIFO order: PASSED")

# Test 2: removing from an empty queue gives an error
q = RingBuffer(3)
try:
    q.dequeue()
    print("Test 2 empty dequeue: FAILED")
except IndexError:
    print("Test 2 empty dequeue: PASSED")

# Test 3: rear goes back to the start of the array (wrap-around)
q = RingBuffer(3)
q.enqueue(1)
q.enqueue(2)
q.enqueue(3)
q.dequeue()
q.dequeue()
q.enqueue(4)
q.enqueue(5)
assert q.to_list() == [3, 4, 5]
print("Test 3 wrap-around: PASSED")

# Test 4: adding to an empty queue
q = RingBuffer(3)
assert q.is_empty()
q.enqueue(10)
assert q.size() == 1
assert not q.is_empty()
print("Test 4 enqueue into empty: PASSED")

# Test 5: peek returns the front item but does not remove it
q = RingBuffer(3)
q.enqueue(5)
q.enqueue(6)
assert q.peek() == 5
assert q.size() == 2
print("Test 5 peek does not remove: PASSED")

# Test 6: clear empties the queue but keeps its capacity
q = RingBuffer(3)
q.enqueue(1)
q.enqueue(2)
q.clear()
assert q.is_empty()
assert q.capacity == 3
print("Test 6 clear: PASSED")

# Test 7: peeking at an empty queue gives an error
q = RingBuffer(3)
try:
    q.peek()
    print("Test 7 empty peek: FAILED")
except IndexError:
    print("Test 7 empty peek: PASSED")

# Test 8: adding to a full queue gives an error
q = RingBuffer(2)
q.enqueue(1)
q.enqueue(2)
try:
    q.enqueue(3)
    print("Test 8 enqueue when full: FAILED")
except OverflowError:
    print("Test 8 enqueue when full: PASSED")

# Test 9: a capacity of 0 or less is not allowed
for bad_capacity in [0, -5]:
    try:
        RingBuffer(bad_capacity)
        print("Test 9 invalid capacity", bad_capacity, ": FAILED")
    except ValueError:
        print("Test 9 invalid capacity", bad_capacity, ": PASSED")

# Test 10: adding several items until the queue is full
q = RingBuffer(4)
for number in [10, 20, 30, 40]:
    q.enqueue(number)
assert q.to_list() == [10, 20, 30, 40]
assert q.size() == 4
assert q.is_full()
print("Test 10 multiple enqueue: PASSED")

# Test 11: size stays the same after many remove-and-add steps,
# which is how the guitar string will use the queue
q = RingBuffer(5)
for number in range(5):
    q.enqueue(number)
for step in range(1000):
    q.enqueue(q.dequeue())
assert q.size() == 5
assert q.to_list() == [0, 1, 2, 3, 4]
print("Test 11 constant size: PASSED")

print("Finished running all tests")