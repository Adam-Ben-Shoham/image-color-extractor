import extcolors
from PIL import Image


class Utilities:

    @staticmethod
    def extract_color(img_url, tolerance=12, limit=10):
        img = Image.open(img_url)

        colors, pixel_count = extcolors.extract_from_image(img, tolerance=tolerance, limit=limit)

        return colors, pixel_count

    @staticmethod
    def organize_colors(color_list, img_pixel_count):

        organized_colors = []

        for color in color_list:
            rgb_tuple = color[0]
            color_pixel_count = color[1]

            hex_code = '#{:02x}{:02x}{:02x}'.format(rgb_tuple[0], rgb_tuple[1], rgb_tuple[2]).upper()

            dominance_percentage = round((color_pixel_count / img_pixel_count) * 100, 2)

            color_list_item = (hex_code, dominance_percentage)
            organized_colors.append(color_list_item)

        return organized_colors

