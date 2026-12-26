# More tests for 332. Reconstruct Itinerary
# These run by themselves after the examples in the problem file pass.

# Each one is (input, input, ..., expected answer).
CASES = [
    ([['JFK', 'AAA']], ['JFK', 'AAA']),
    ([['JFK', 'AAA'], ['AAA', 'JFK'], ['JFK', 'AAA']], ['JFK', 'AAA', 'JFK', 'AAA']),
    ([['EZE', 'AXA'], ['TIA', 'ANU'], ['ANU', 'JFK'], ['JFK', 'ANU'], ['ANU', 'EZE'], ['TIA', 'ANU'], ['AXA', 'TIA'], ['TIA', 'JFK'], ['ANU', 'TIA'], ['JFK', 'TIA']], ['JFK', 'ANU', 'EZE', 'AXA', 'TIA', 'ANU', 'JFK', 'TIA', 'ANU', 'TIA', 'JFK']),
    ([['JFK', 'ZZZ'], ['ZZZ', 'JFK'], ['JFK', 'AAA']], ['JFK', 'ZZZ', 'JFK', 'AAA']),
    ([['JFK', 'ZZZ']], ['JFK', 'ZZZ']),
    ([['ZZZ', 'JFK'], ['JFK', 'SFO'], ['SFO', 'JFK'], ['JFK', 'ZZZ']], ['JFK', 'SFO', 'JFK', 'ZZZ', 'JFK']),
    ([['JFK', 'ZZZ'], ['ZZZ', 'JFK'], ['JFK', 'ZZZ'], ['JFK', 'ZZZ'], ['ZZZ', 'JFK'], ['JFK', 'ZZZ'], ['ZZZ', 'JFK']], ['JFK', 'ZZZ', 'JFK', 'ZZZ', 'JFK', 'ZZZ', 'JFK', 'ZZZ']),
    ([['SFO', 'JFK'], ['JFK', 'ZZZ'], ['ZZZ', 'SFO']], ['JFK', 'ZZZ', 'SFO', 'JFK']),
    ([['JFK', 'ZZZ'], ['ZZZ', 'AAA'], ['AAA', 'JFK'], ['JFK', 'AAA'], ['AAA', 'JFK']], ['JFK', 'AAA', 'JFK', 'ZZZ', 'AAA', 'JFK']),
    ([['JFK', 'ATL']], ['JFK', 'ATL']),
    ([['JFK', 'AAA'], ['JFK', 'AAA'], ['JFK', 'AAA'], ['AAA', 'JFK'], ['AAA', 'JFK']], ['JFK', 'AAA', 'JFK', 'AAA', 'JFK', 'AAA']),
    ([['JFK', 'ZZZ'], ['JFK', 'SFO'], ['SFO', 'KUL'], ['KUL', 'SFO'], ['ZZZ', 'JFK'], ['SFO', 'ZZZ']], ['JFK', 'SFO', 'KUL', 'SFO', 'ZZZ', 'JFK', 'ZZZ']),
    ([['ATL', 'JFK'], ['JFK', 'ATL'], ['JFK', 'ATL']], ['JFK', 'ATL', 'JFK', 'ATL']),
    ([['JFK', 'ZZZ'], ['AAA', 'SFO'], ['ZZZ', 'AAA']], ['JFK', 'ZZZ', 'AAA', 'SFO']),
    ([['AAA', 'NRT'], ['JFK', 'AAA']], ['JFK', 'AAA', 'NRT']),
    ([['JFK', 'SFO']], ['JFK', 'SFO']),
    ([['JFK', 'SFO'], ['JFK', 'SFO'], ['JFK', 'SFO'], ['SFO', 'JFK'], ['SFO', 'JFK']], ['JFK', 'SFO', 'JFK', 'SFO', 'JFK', 'SFO']),
    ([['ZZZ', 'AAA'], ['AAA', 'JFK'], ['JFK', 'AAA'], ['JFK', 'ZZZ'], ['JFK', 'ZZZ'], ['ZZZ', 'JFK'], ['AAA', 'JFK']], ['JFK', 'AAA', 'JFK', 'ZZZ', 'AAA', 'JFK', 'ZZZ', 'JFK']),
    ([['JFK', 'ATL'], ['ATL', 'JFK'], ['JFK', 'ATL'], ['ATL', 'JFK'], ['ATL', 'JFK'], ['JFK', 'ATL']], ['JFK', 'ATL', 'JFK', 'ATL', 'JFK', 'ATL', 'JFK']),
    ([['JFK', 'ZZZ'], ['JFK', 'ZZZ'], ['ZZZ', 'JFK'], ['ZZZ', 'JFK'], ['JFK', 'ZZZ'], ['JFK', 'ZZZ'], ['ZZZ', 'JFK']], ['JFK', 'ZZZ', 'JFK', 'ZZZ', 'JFK', 'ZZZ', 'JFK', 'ZZZ']),
    ([['JFK', 'ZZZ'], ['ZZZ', 'KUL'], ['ZZZ', 'JFK'], ['JFK', 'ZZZ']], ['JFK', 'ZZZ', 'JFK', 'ZZZ', 'KUL']),
    ([['JFK', 'SFO'], ['SFO', 'JFK'], ['JFK', 'SFO']], ['JFK', 'SFO', 'JFK', 'SFO']),
    ([['KUL', 'JFK'], ['JFK', 'KUL'], ['JFK', 'KUL'], ['KUL', 'JFK'], ['JFK', 'KUL']], ['JFK', 'KUL', 'JFK', 'KUL', 'JFK', 'KUL']),
    ([['ATL', 'NRT'], ['JFK', 'ATL'], ['NRT', 'JFK'], ['SFO', 'ATL'], ['ATL', 'SFO']], ['JFK', 'ATL', 'SFO', 'ATL', 'NRT', 'JFK']),
    ([['JFK', 'KUL'], ['KUL', 'JFK'], ['JFK', 'KUL']], ['JFK', 'KUL', 'JFK', 'KUL']),
    ([['JFK', 'ATL'], ['ATL', 'JFK'], ['KUL', 'ATL'], ['ATL', 'KUL']], ['JFK', 'ATL', 'KUL', 'ATL', 'JFK']),
]

SPEED = []
