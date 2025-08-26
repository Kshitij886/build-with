from hypothesis import given,settings, strategies as st
from faker import Faker
import test3

failed = 0 
passed = 0
fake = Faker()
@settings(deadline = 1000)
@given(urls=st.lists(st.builds(fake.uri), min_size = 2, max_size = 10))
def test_analyze_urls(urls):
    print(f'Testing with url {urls}')
    results = test3.analyze_urls(urls)
    print(results)
    for url in urls: 
        try:
            assert url in results
            assert isinstance(results[url], int)
            assert results[url] >= 0
        except AssertionError:
            failed += 1
            print(f'Test failed for url {url}')
        else:
            passed += 1
    print(f'Current Passed = {passed}, Failed = {failed}')

print(f'Passed = {passed}')
print(f'Failed = {failed}')
