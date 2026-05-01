#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_seed_inventory.py                                 :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: belaindr <belaindr@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/04/13 11:53:03 by belaindr            #+#    #+#            #
#   Updated: 2026/04/13 13:59:33 by belaindr           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

def ft_seed_inventory(seed_type: str, quantity: int, unit: str):
    name: str = "tomato"
    more_unit: str = "packets"
    if (unit == "packets"):
        more_unit = unit + " avalaible"
        name = seed_type.capitalize() + " seeds: "
    elif (unit == "grams"):
        more_unit = unit + " total"
        name = seed_type.capitalize() + " seeds: "
    elif (unit == "area"):
        more_unit = unit + " square metes"
        name = seed_type.capitalize() + " seeds: covers"
    print(name, quantity, more_unit)
