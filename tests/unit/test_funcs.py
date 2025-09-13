from helloworld.func import func

def test_increment():
	assert func.increment(1) == 2
	assert func.increment(0) == 1
