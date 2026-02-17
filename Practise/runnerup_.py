# -------------------------------
# 1. RUNNER-UP TEAM FINDER
# -------------------------------

# def runner_up_teams():
#     n = int(input("Enter number of teams: "))
#     teams = {}

#     for _ in range(n):
#         name, score = input("Enter name score: ").split()
#         teams[name] = int(score)

#     unique_scores = sorted(set(teams.values()))
#     runner_up = unique_scores[-2]

#     runner_up_list = sorted([name for name, sc in teams.items() if sc == runner_up])
#     print("\nRunner-up Teams:", ", ".join(runner_up_list))



# 2. HIGHEST MARKS FINDER


# def highest_marks(records):
#     scores = [int(r[1]) for r in records]
#     top = max(scores)
#     return [r[0] for r in records if int(r[1]) == top]


# def get_highest_marks():
#     n = int(input("\nHow many students: "))
#     records = []

#     for _ in range(n):
#         name, score = input("Enter name,score: ").split(",")
#         records.append([name.strip(), score.strip()])

#     top_students = highest_marks(records)
#     print("Highest Scorers:", ", ".join(top_students))



# # 3. ROTATE RIGHT IF VOWEL EXISTS


# # def rotate_right(lst):
# #     return lst[1:] + [lst[0]]


# # def vowel_rotation():
# #     items = input("\nEnter comma-separated characters: ").split(",")
# #     vowels = "aeiouAEIOU"

# #     for x in items:
# #         if x in vowels:
# #             items = rotate_right(items)

# #     print("After Rotation:", "".join(items))


# # -------------------------------
# # 4. AVERAGE + BELOW-AVERAGE
# # -------------------------------

# def avg_and_below():
#     a = [100, 80, 90]
#     avg = sum(a) / len(a)

#     print("\nAverage:", avg)
#     below = [x for x in a if x <= avg]
#     print("Below or equal to average:", below)


# # -------------------------------
# # MAIN EXECUTION
# # -------------------------------

# def main():
#     print("\n--- RUNNER-UP TEAMS ---")
#     runner_up_teams()

#     print("\n--- HIGHEST MARKS ---")
#     get_highest_marks()

#     print("\n--- VOWEL ROTATION ---")
#     vowel_rotation()

#     print("\n--- AVERAGE CHECK ---")
#     avg_and_below
