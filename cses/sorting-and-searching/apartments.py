if __name__ == "__main__":
    n, m, k = map(int, input().split())
    applicants_demands = list(map(int, input().split()))
    available_apartments = list(map(int, input().split()))

    applicants_demands.sort()
    available_apartments.sort()

    i = 0  # applicant
    j = 0  # apartment
    res = 0

    while i < n and j < m:
        lower_lim = applicants_demands[i] - k
        upper_lim = applicants_demands[i] + k

        if available_apartments[j] < lower_lim:
            # Apartment is too small
            j += 1

        elif available_apartments[j] > upper_lim:
            # Apartment is too large for this applicant
            i += 1

        else:
            # match
            res += 1
            i += 1
            j += 1

    print(res)