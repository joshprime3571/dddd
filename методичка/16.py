class Wizard:
    def __init__(this, _Name, _Rating, _Age):
        this.m_szName = _Name
        this.m_nRating = max(1, min(100, _Rating))
        this.m_nAge = _Age

    def __str__(this):
        return f"Wizzard {this.m_szName} with {this.m_nRating} rating looks {this.m_nAge} years old"

    def change_rating(this, value):
        old_rating = this.m_nRating
        this.m_nRating = max(1, min(100, this.m_nRating + value))
        actual_change = this.m_nRating - old_rating
        
        if actual_change > 0:
            this.m_nAge = max(18, this.m_nAge - (abs(actual_change) // 10))
        elif actual_change < 0:
            this.m_nAge += abs(actual_change) // 10

    def __iadd__(this, string):
        this.change_rating(len(string))
        return this

    def __call__(this, argument):
        return (argument - this.m_nAge) * this.m_nRating

    def _get_params(this):
        return (this.m_nRating, this.m_nAge, this.m_szName)

    def __eq__(this, other):
        return this._get_params() == other._get_params()

    def __ne__(this, other):
        return this._get_params() != other._get_params()

    def __lt__(this, other):
        return this._get_params() < other._get_params()

    def __le__(this, other):
        return this._get_params() <= other._get_params()

    def __gt__(this, other):
        return this._get_params() > other._get_params()

    def __ge__(this, other):
        return this._get_params() >= other._get_params()

if __name__ == "__main__":
    pWizzard = Wizard("гарри", 50, 100)
    print(pWizzard)
    pWizzard.change_rating(25)
    print(pWizzard)
    pWizzard += "альхамдулля"
    print(pWizzard)
    print(pWizzard(150))
    pWizzard1 = Wizard("поттер", 50, 100)
    pWizzard2 = Wizard("осел из шрека", 50, 100)
    print(pWizzard1 < pWizzard2)
    print(pWizzard1 == pWizzard2)