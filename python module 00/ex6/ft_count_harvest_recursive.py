#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_count_harvest_recursive.py                        :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: belaindr <belaindr@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/04/13 11:26:18 by belaindr            #+#    #+#            #
#   Updated: 2026/04/13 13:50:07 by belaindr           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

def ft_count_harvest_recursive():
    days = int(input("Days until harvest: "))

    def count(days):
        if (days > 0):
            count(days - 1)
            print("Day ", days)
    count(days)
    print("Harvest day!")
