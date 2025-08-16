from configapp.models import *
from django.db.models import *

# 1
# for i in range(3):
#     Viloyat.objects.create(
#         title="viloyat1",
#         hokim="akalar",
#         aholi_soni=10000
#     )


# for j in range(16, 19):
#     viloyat = Viloyat.objects.get(id=j)
#     for i in range(1, 4):
#         Tuman.objects.create(
#             title=f"tuman{i}",
#             hokim="SBA",
#             aholi_soni=7000,
#             viloyat=viloyat
#         )


# for j in range(22,31):
#     tuman = Tuman.objects.get(id=j)
#     for i in range(1,4):
#         Qishloq.objects.create(
#             title="qishloq1",
#             aholi_soni=7000,
#             manzili= 'andijan',
#             mahalla_soni=2500,
#             tuman=tuman
#         )



# 2
# vil = Viloyat.objects.annotate(tuman_soni=Count('tuman')).values('title','tuman_soni')
# print(vil)

# 3
# vil = Viloyat.objects.annotate(qishloq_soni=Count('tuman__qishloq')).values('title','qishloq_soni')
# print(vil)

# 4
# vil = Viloyat.objects.filter(tuman__qishloq__mahalla_soni__gt=5).annotate(mahalla_soni=Count('tuman__qishloq')).values('title','mahalla_soni')
# print(vil)

# 5
# tum = Tuman.objects.filter(qishloq__aholi_soni__gt=1000).annotate(qishloq_aholi_soni=Count('qishloq')).values('title','qishloq_aholi_soni')
# print(tum)

# 6
# vil = Viloyat.objects.filter(tuman__qishloq__aholi_soni__gt=5000).annotate(qishloq=Count('tuman__qishloq')).values('title','qishloq')
# print(vil)

# 7

# for vil in Viloyat.objects.all():
#     eng_kop_qishloq = Qishloq.objects.filter(tuman__viloyat=vil).order_by('-aholi_soni').first()
#     print(vil)