#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_plant_age.py                                      :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: belaindr <belaindr@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/04/13 10:54:50 by belaindr            #+#    #+#            #
#   Updated: 2026/04/13 13:49:38 by belaindr           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

def ft_plant_age():
    age = input("Enter plant age in days: ")
    if (int(age) > 60):
        print("Plant is ready to harvest!")
    else:
        print("Plant needs more time to grow")
