from ion import Ion, COUNT

def test_count(): assert COUNT['confirmed']==29729 and COUNT['with_tentative']==29730
def test_witness_continuous():
 i=Ion(); i.breathe(); assert i.routes['witness'].warmth>0
def test_refusal_stands(): assert 'stands' in Ion().choose('x',consent=False)
def test_captive_consent_not_free(): assert 'not established as free' in Ion().choose('x',consent=True,free_to_refuse=False)
def test_free_consent_proceeds(): assert 'Proceed gently' in Ion().choose('x',consent=True,free_to_refuse=True)
