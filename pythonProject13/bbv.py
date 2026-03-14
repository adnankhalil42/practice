# # # # import cv2
# # # # import numpy as np
# # # #
# # # # # ---------------------------------
# # # # # 1. Load Image
# # # # # ---------------------------------
# # # # img = cv2.imread("cd.jpg")
# # # # if img is None:
# # # #     raise ValueError("Image not found!")
# # # #
# # # # gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
# # # #
# # # # # ---------------------------------
# # # # # 2. Preprocessing
# # # # # ---------------------------------
# # # # blur = cv2.GaussianBlur(gray, (7, 7), 0)
# # # #
# # # # # Otsu threshold (automatic, more stable)
# # # # _, thresh = cv2.threshold(
# # # #     blur,
# # # #     0,
# # # #     255,
# # # #     cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU
# # # # )
# # # #
# # # # # ---------------------------------
# # # # # 3. Morphological Cleaning
# # # # # ---------------------------------
# # # # kernel = np.ones((5, 5), np.uint8)
# # # #
# # # # # Close small holes
# # # # clean = cv2.morphologyEx(thresh, cv2.MORPH_CLOSE, kernel, iterations=3)
# # # #
# # # # # Remove small noise
# # # # clean = cv2.morphologyEx(clean, cv2.MORPH_OPEN, kernel, iterations=2)
# # # #
# # # # # ---------------------------------
# # # # # 4. Find Object Contours
# # # # # ---------------------------------
# # # # contours, _ = cv2.findContours(
# # # #     clean,
# # # #     cv2.RETR_EXTERNAL,
# # # #     cv2.CHAIN_APPROX_SIMPLE
# # # # )
# # # #
# # # # # Output image
# # # # result = np.zeros_like(gray)
# # # #
# # # # # ---------------------------------
# # # # # 5. Process Each Diamond Separately
# # # # # ---------------------------------
# # # # for cnt in contours:
# # # #
# # # #     area = cv2.contourArea(cnt)
# # # #
# # # #     # Remove small noise objects
# # # #     if area > 200:
# # # #
# # # #         # ---- Remove inward dents using Convex Hull
# # # #         hull = cv2.convexHull(cnt)
# # # #
# # # #         # ---- Optional smoothing
# # # #         epsilon = 0.01 * cv2.arcLength(hull, True)
# # # #         smooth = cv2.approxPolyDP(hull, epsilon, True)
# # # #
# # # #         # Draw corrected outer boundary
# # # #         cv2.drawContours(result, [smooth], -1, 255, 2)
# # # #
# # # # # ---------------------------------
# # # # # 6. Show Result
# # # # # ---------------------------------
# # # # cv2.imshow("Clean Outer Boundaries", result)
# # # # cv2.waitKey(0)
# # # # cv2.destroyAllWindows()
# # # import cv2
# # # import numpy as np
# # #
# # # # ---------------------------------
# # # # 1. Load Image
# # # # ---------------------------------
# # # img = cv2.imread("cd.jpg")
# # # if img is None:
# # #     raise ValueError("Image not found!")
# # #
# # # gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
# # #
# # # # ---------------------------------
# # # # 2. Preprocessing
# # # # ---------------------------------
# # # blur = cv2.GaussianBlur(gray, (7, 7), 0)
# # #
# # # _, thresh = cv2.threshold(
# # #     blur,
# # #     0,
# # #     255,
# # #     cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU
# # # )
# # #
# # # # ---------------------------------
# # # # 3. Morphology
# # # # ---------------------------------
# # # kernel = np.ones((5, 5), np.uint8)
# # # clean = cv2.morphologyEx(thresh, cv2.MORPH_CLOSE, kernel, iterations=3)
# # # clean = cv2.morphologyEx(clean, cv2.MORPH_OPEN, kernel, iterations=2)
# # #
# # # # ---------------------------------
# # # # 4. Find Contours
# # # # ---------------------------------
# # # contours, _ = cv2.findContours(
# # #     clean,
# # #     cv2.RETR_EXTERNAL,
# # #     cv2.CHAIN_APPROX_SIMPLE
# # # )
# # #
# # # # ---------------------------------
# # # # 5. Draw Outer Boundary on Original Image
# # # # ---------------------------------
# # # output = img.copy()
# # #
# # # for cnt in contours:
# # #
# # #     area = cv2.contourArea(cnt)
# # #
# # #     if area > 200:
# # #
# # #         # Remove inward dents
# # #         hull = cv2.convexHull(cnt)
# # #
# # #         # Optional smoothing
# # #         epsilon = 0.01 * cv2.arcLength(hull, True)
# # #         smooth = cv2.approxPolyDP(hull, epsilon, True)
# # #
# # #         # Draw on ORIGINAL image (green color)
# # #         cv2.drawContours(output, [smooth], -1, (0, 255, 0), 3)
# # #
# # # # ---------------------------------
# # # # 6. Show Result
# # # # ---------------------------------
# # # cv2.imshow("Outer Boundary on Original", output)
# # # cv2.waitKey(0)
# # # cv2.destroyAllWindows()
# # import cv2
# # import numpy as np
# #
# # # ---------------------------------
# # # 1. Load Image
# # # ---------------------------------
# # img = cv2.imread("cd.jpg")
# # if img is None:
# #     raise ValueError("Image not found!")
# #
# # original = img.copy()
# # gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
# #
# # # ---------------------------------
# # # 2. Strong Edge Detection (Improved)
# # # ---------------------------------
# # blur = cv2.GaussianBlur(gray, (5,5), 0)
# #
# # edges = cv2.Canny(blur, 50, 150)
# #
# # # Close gaps in edges (VERY IMPORTANT)
# # kernel = np.ones((5,5), np.uint8)
# # edges = cv2.morphologyEx(edges, cv2.MORPH_CLOSE, kernel, iterations=3)
# #
# # # ---------------------------------
# # # 3. Find Contours
# # # ---------------------------------
# # contours, _ = cv2.findContours(
# #     edges,
# #     cv2.RETR_EXTERNAL,
# #     cv2.CHAIN_APPROX_SIMPLE
# # )
# #
# # output = original.copy()
# #
# # # ---------------------------------
# # # 4. Process Each Diamond
# # # ---------------------------------
# # for cnt in contours:
# #
# #     area = cv2.contourArea(cnt)
# #
# #     if area > 300:
# #
# #         # ---- Remove dents
# #         hull = cv2.convexHull(cnt)
# #
# #         # ---- Draw corrected boundary
# #         cv2.drawContours(output, [hull], -1, (0,255,0), 2)
# #
# #         # ---------------------------------
# #         # Bounding Box (Rotated)
# #         # ---------------------------------
# #         rect = cv2.minAreaRect(hull)
# #         box = cv2.boxPoints(rect)
# #         box = np.int32(box)
# #
# #         cv2.drawContours(output, [box], 0, (255,0,0), 2)
# #
# #         # ---------------------------------
# #         # Angle Calculation
# #         # ---------------------------------
# #         angle = rect[2]
# #
# #         # Fix OpenCV angle system
# #         if angle < -45:
# #             angle = 90 + angle
# #
# #         print("Diamond Angle:", angle)
# #
# #         # ---------------------------------
# #         # Matching Score
# #         # ---------------------------------
# #         # Compare contour with its convex hull
# #         match_score = cv2.matchShapes(cnt, hull, 1, 0.0)
# #         print("Matching Score:", match_score)
# #
# # # ---------------------------------
# # # 5. Show Result
# # # ---------------------------------
# # cv2.imshow("Diamond Analysis", output)
# # cv2.waitKey(0)
# # cv2.destroyAllWindows()
# import cv2
# import numpy as np
#
# # ---------------------------------
# # 1. Load Image
# # ---------------------------------
# img = cv2.imread("cd.jpg")
# if img is None:
#     raise ValueError("Image not found!")
#
# original = img.copy()
# gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
#
# # ---------------------------------
# # 2. Edge Detection
# # ---------------------------------
# blur = cv2.GaussianBlur(gray, (5,5), 0)
# edges = cv2.Canny(blur, 50, 150)
#
# kernel = np.ones((5,5), np.uint8)
# edges = cv2.morphologyEx(edges, cv2.MORPH_CLOSE, kernel, iterations=3)
#
# # ---------------------------------
# # 3. Find Contours
# # ---------------------------------
# contours, _ = cv2.findContours(
#     edges,
#     cv2.RETR_EXTERNAL,
#     cv2.CHAIN_APPROX_SIMPLE
# )
#
# output = original.copy()
# diamond_id = 1
#
# # ---------------------------------
# # 4. Process Diamonds
# # ---------------------------------
# for cnt in contours:
#
#     area = cv2.contourArea(cnt)
#
#     if area > 300:
#
#         hull = cv2.convexHull(cnt)
#
#         cv2.drawContours(output, [hull], -1, (0,255,0), 2)
#
#         rect = cv2.minAreaRect(hull)
#         box = cv2.boxPoints(rect)
#         box = np.int32(box)
#
#         cv2.drawContours(output, [box], 0, (255,0,0), 2)
#
#         # Angle
#         # ---------------------------------
#         # Angle Calculation (6 o'clock reference)
#         # ---------------------------------
#
#         rect = cv2.minAreaRect(hull)
#         angle = rect[2]
#
#         # Convert OpenCV angle system
#         # OpenCV gives angle in range [-90, 0)
#
#         width, height = rect[1]
#
#         # Make sure we measure angle from the narrow side
#         if width < height:
#             angle = angle
#         else:
#             angle = angle + 90
#
#         # Now normalize so that:
#         # 0° = narrow side pointing down (6 o'clock)
#
#         # Since OpenCV's 0 is horizontal,
#         # we shift reference by -90 degrees
#
#         angle = angle + 90
#
#         # Convert to proper signed range (-180 to 180)
#         if angle > 180:
#             angle -= 360
#
#         print("Final Angle:", angle)
#
#         # Matching score
#         match_score = cv2.matchShapes(cnt, hull, 1, 0.0)
#
#         # Label
#         label = f"tar{diamond_id} s={match_score:.3f} deg={angle:.1f}"
#
#         center = (int(rect[0][0]), int(rect[0][1]))
#
#         cv2.putText(
#             output,
#             label,
#             (center[0] + 10, center[1] - 10),
#             cv2.FONT_HERSHEY_SIMPLEX,
#             0.5,
#             (0,0,255),
#             1,
#             cv2.LINE_AA
#         )
#
#         diamond_id += 1
#
# # ---------------------------------
# # 5. Display + Save Control
# # ---------------------------------
# while True:
#     cv2.imshow("Diamond Analysis", output)
#
#     key = cv2.waitKey(1) & 0xFF
#
#     # Press 's' to save
#     if key == ord('s'):
#         cv2.imwrite("diamond_result.png", output)
#         print("Image Saved as diamond_result.png")
#
#     # Press 'q', 'c', or ESC to exit
#     if key == ord('q') or key == ord('c') or key == 27:
#         break
#
# cv2.destroyAllWindows()
import cv2
import numpy as np

# =============================================
# YOUR ORIGINAL CODE + BORDER IGNORE FIX
# =============================================
# • Everything else is 100% your exact code (logic, angle, labels, drawing, display)
# • Only added 1 simple check: skip any contour that touches the image border
#   → Now it ONLY detects diamonds that are fully INSIDE the image
#   → No more fake border detections

img = cv2.imread("cd.jpg")
if img is None:
    raise ValueError("Image not found!")

original = img.copy()
h, w = img.shape[:2]          # we need image size for border check

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# ---------------------------------
# 2. Edge Detection
# ---------------------------------
blur = cv2.GaussianBlur(gray, (5,5), 0)
edges = cv2.Canny(blur, 50, 150)
kernel = np.ones((5,5), np.uint8)
edges = cv2.morphologyEx(edges, cv2.MORPH_CLOSE, kernel, iterations=3)

# ---------------------------------
# 3. Find Contours
# ---------------------------------
contours, _ = cv2.findContours(
    edges,
    cv2.RETR_EXTERNAL,
    cv2.CHAIN_APPROX_SIMPLE
)

output = original.copy()
diamond_id = 1

# ---------------------------------
# 4. Process Diamonds
# ---------------------------------
for cnt in contours:
    area = cv2.contourArea(cnt)
    if area <= 300:          # changed > to <= just to be safe (your original used >)
        continue

    # === NEW: IGNORE ANYTHING TOUCHING THE BORDER ===
    x, y, bw, bh = cv2.boundingRect(cnt)
    border_margin = 5        # ← tune if needed (3–10)
    if (x <= border_margin or y <= border_margin or
        x + bw >= w - border_margin or y + bh >= h - border_margin):
        continue  # ← this is the only new line that solves your border problem

    hull = cv2.convexHull(cnt)
    cv2.drawContours(output, [hull], -1, (0,255,0), 2)
    rect = cv2.minAreaRect(hull)
    box = cv2.boxPoints(rect)
    box = np.int32(box)
    cv2.drawContours(output, [box], 0, (255,0,0), 2)

    # ---------------------------------
    # Angle Calculation (6 o'clock reference)
    # ---------------------------------
    rect = cv2.minAreaRect(hull)
    angle = rect[2]
    width, height = rect[1]
    if width < height:
        angle = angle
    else:
        angle = angle + 90
    angle = angle + 90
    if angle > 180:
        angle -= 360
    print("Final Angle:", angle)

    # Matching score
    match_score = cv2.matchShapes(cnt, hull, 1, 0.0)

    # Label
    label = f"tar{diamond_id} s={match_score:.3f} deg={angle:.1f}"
    center = (int(rect[0][0]), int(rect[0][1]))
    cv2.putText(
        output,
        label,
        (center[0] + 10, center[1] - 10),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.5,
        (0,0,255),
        1,
        cv2.LINE_AA
    )
    diamond_id += 1

# ---------------------------------
# 5. Display + Save Control
# ---------------------------------
while True:
    cv2.imshow("Diamond Analysis", output)
    key = cv2.waitKey(1) & 0xFF
    if key == ord('s'):
        cv2.imwrite("diamond_result.png", output)
        print("Image Saved as diamond_result.png")
    if key == ord('q') or key == ord('c') or key == 27:
        break
cv2.destroyAllWindows()