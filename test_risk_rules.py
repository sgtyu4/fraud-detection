from risk_rules import label_risk, score_transaction


def test_label_risk_thresholds():
    assert label_risk(10) == "low"
    assert label_risk(35) == "medium"
    assert label_risk(75) == "high"


def test_large_amount_adds_risk():
    tx = {
        "device_risk_score": 10,
        "is_international": 0,
        "amount_usd": 1200,
        "velocity_24h": 1,
        "failed_logins_24h": 0,
        "prior_chargebacks": 0,
    }
    assert score_transaction(tx) >= 25


def make_tx(**overrides):
    """A clean, low-risk baseline transaction; override one field at a time."""
    tx = {
        "device_risk_score": 10,
        "is_international": 0,
        "amount_usd": 20,
        "velocity_24h": 1,
        "failed_logins_24h": 0,
        "prior_chargebacks": 0,
    }
    tx.update(overrides)
    return tx


def test_baseline_transaction_scores_zero():
    assert score_transaction(make_tx()) == 0


def test_high_risk_device_adds_risk():
    assert score_transaction(make_tx(device_risk_score=80)) == 25
    assert score_transaction(make_tx(device_risk_score=50)) == 10


def test_international_adds_risk():
    assert score_transaction(make_tx(is_international=1)) == 15


def test_high_velocity_adds_risk():
    assert score_transaction(make_tx(velocity_24h=8)) == 20
    assert score_transaction(make_tx(velocity_24h=4)) == 5


def test_prior_chargebacks_add_risk():
    assert score_transaction(make_tx(prior_chargebacks=2)) == 20
    assert score_transaction(make_tx(prior_chargebacks=1)) == 5


def test_risky_profile_scores_higher_than_safe_profile():
    safe = make_tx()
    risky = make_tx(
        device_risk_score=85,
        is_international=1,
        velocity_24h=8,
        failed_logins_24h=6,
        prior_chargebacks=2,
        amount_usd=1400,
    )
    assert score_transaction(risky) > score_transaction(safe)
    assert label_risk(score_transaction(risky)) == "high"


def test_score_is_capped_between_0_and_100():
    worst = make_tx(
        device_risk_score=99, is_international=1, velocity_24h=20,
        failed_logins_24h=20, prior_chargebacks=5, amount_usd=5000,
    )
    assert score_transaction(worst) == 100
    assert score_transaction(make_tx()) >= 0
