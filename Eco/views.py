from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.db import connection
from django.http import JsonResponse

# from happytransformer import HappyGeneration, GENSettings
# from .story_gen import generate_story
# from django.shortcuts import render
# from transformers import pipeline

# Load GPT-2 model 1 time
# generator = pipeline("text-generation", model="gpt2")


def show(request):
    return render(request, 'index.html')


def login(request):
    if request.method == "POST":
        user_id = request.POST.get("user_id")
        password = request.POST.get("password")

        # -------- ADMIN LOGIN --------
        if user_id == "admin" and password == "admin":
            request.session["user_id"] = "admin"
            return HttpResponse(
                "<script>alert('Admin Login Successful');window.location='/admin_home';</script>"
            )

        # -------- NORMAL USER LOGIN --------
        cursor = connection.cursor()
        cursor.execute(
            "SELECT * FROM user_register WHERE user_id=%s AND password=%s",
            [user_id, password]
        )
        user = cursor.fetchone()

        if user:
            request.session["user_id"] = user_id
            return HttpResponse(
                "<script>alert('User Login Successful');window.location='/user_home';</script>"
            )

        return HttpResponse(
            "<script>alert('Invalid Username or Password');window.location='/login';</script>"
        )

    return render(request, "login.html")



# def animal_presence_count():
#     cursor = connection.cursor()
#
#     # Count Animal Alerts
#     cursor.execute("""
#         SELECT COUNT(*)
#         FROM animal_presence ap
#         INNER JOIN device_register d ON ap.device_id = d.device_id
#         WHERE ap.status = 1
#     """)
#     animal_alerts = cursor.fetchone()[0]
#
#     # Count Fire Alerts
#     cursor.execute("SELECT COUNT(*) FROM fire_presence WHERE status = 1")
#     fire_alerts = cursor.fetchone()[0]
#
#     return {
#         "animal_presence_count": animal_alerts,
#         "fire_presence_count": fire_alerts
#     }

def animal_presence_count(request):
    cursor = connection.cursor()

    # Count Animal Alerts
    cursor.execute("""
        SELECT COUNT(*)
        FROM animal_presence ap
        INNER JOIN device_register d ON ap.device_id = d.device_id
        WHERE ap.status = 1
    """)
    animal_alerts = cursor.fetchone()[0]

    # Count Fire Alerts
    cursor.execute("SELECT COUNT(*) FROM fire_presence WHERE status = 1")
    fire_alerts = cursor.fetchone()[0]

    return JsonResponse({
        "animal_presence_count": animal_alerts,
        "fire_presence_count": fire_alerts
    })

def view_alerts(request, device_id):
    cursor = connection.cursor()

    cursor.execute("""
        SELECT ap.status, fp.status
        FROM animal_presence ap
        JOIN fire_presence fp ON ap.id = fp.id
        WHERE ap.id = %s
    """, [device_id])

    row = cursor.fetchone()

    animal_status = row[0]
    fire_status = row[1]

    return render(request, "admin_home.html", {
        "animal_status": animal_status,
        "fire_status": fire_status
    })






# def admin_home(request):
#     if request.session.get("user_id") == "admin":
#        context=animal_presence_count(request)
#        return render(request, "admin_home.html", context)
#     return redirect('login')


def admin_home(request):
    if request.session.get("user_id") == "admin":
        cursor = connection.cursor()

        cursor.execute("""
            SELECT COUNT(*)
            FROM animal_presence ap
            INNER JOIN device_register d ON ap.device_id = d.device_id
            WHERE ap.status = 1
        """)
        animal_alerts = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM fire_presence WHERE status = 1")
        fire_alerts = cursor.fetchone()[0]

        context = {
            "animal_presence_count": animal_alerts,
            "fire_presence_count": fire_alerts
        }

        return render(request, "admin_home.html", context)
    return redirect('login')

def user_home(request):
    if request.session.get("user_id") and request.session["user_id"] != "admin":
        return render(request, 'index.html', {"user_id": request.session["user_id"]})
    return redirect('login')


def user_register(request):
    if request.method == "POST":
        name = request.POST['name']
        address = request.POST['address']
        phone = request.POST['phone']
        user_id = request.POST.get('userid')
        password = request.POST['password']

        cursor = connection.cursor()
        if not phone.isdigit():
            return HttpResponse(
                "<script>alert('Phone number must contain only digits');window.location='/register';</script>"
            )

            # 2️⃣ Phone number length validation (10 digits)
        if len(phone) != 10:
            return HttpResponse(
                "<script>alert('Phone number must be exactly 10 digits');window.location='/register';</script>"
            )

        cursor.execute("SELECT COUNT(*) FROM user_register WHERE user_id = %s", [user_id])
        exists = cursor.fetchone()[0]

        if exists > 0:
            return HttpResponse(
                "<script>alert('User ID already exists! Choose another.');window.location='/register';</script>"
            )

        cursor.execute("""
            INSERT INTO user_register (name, address, phone, user_id, password)
            VALUES (%s, %s, %s, %s, %s)
        """, [name, address, phone, user_id, password])

        return HttpResponse("<script>alert('Registration Successfully');window.location='login';</script>")
    return redirect(registration_link)




    # return HttpResponse("Invalid Request Method")

def registration_link(request):
    return render(request, 'Register.html')



def officer_register(request):
    if request.method == "POST":
        idforest_office = request.POST['idforest_office']
        address = request.POST['address']
        phone = request.POST['phone']
        latitude = request.POST.get('latitude')
        longitude = request.POST['longitude']

        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO forest_office (idforest_office, address, phone, latitude, longitude)
            VALUES (%s, %s, %s, %s, %s)
        """, [idforest_office, address, phone, latitude, longitude])

        return HttpResponse(
            "<script>alert('Registration Successfully');window.location='/login';</script>"
        )

    return render(request, "office_register.html")



from django.db import connection

def device_register(request, idforest_office):
    if request.method == "POST":
        address = request.POST['address']
        # phone = request.POST['phone']
        latitude = request.POST.get('latitude')
        longitude = request.POST.get('longitude')

        cursor = connection.cursor()
        cursor.execute("""
            INSERT INTO device_register (address, latitude, longitude, idforest_office)
            VALUES (%s, %s, %s, %s)
        """, [address, latitude, longitude, idforest_office])

        return HttpResponse(
            "<script>alert('Device Registered Successfully');window.location='/login';</script>"
        )


    return render(request,"device_register.html")


def view_offices(request):
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM forest_office")
    rows = cursor.fetchall()
    print(rows)
    offices = []
    for row in rows:
        offices.append({
            'idforest_office': row[0],
            'address': row[1],
            'phone': row[2],
            'latitude': row[3],
            'longitude': row[4]
        })

    return render(request, "admin_view_office.html", {"offices": offices})

def edit_office(request, office_id):
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM forest_office WHERE idforest_office=%s", [office_id])
    data = cursor.fetchone()

    if request.method == "POST":
        address = request.POST['address']
        phone = request.POST['phone']
        latitude = request.POST['latitude']
        longitude = request.POST['longitude']

        cursor.execute("""
            UPDATE forest_office SET address=%s, phone=%s, latitude=%s, longitude=%s
            WHERE idforest_office=%s
        """, [address, phone, latitude, longitude, office_id])

        return redirect(view_offices)

    return render(request, "edit_office.html", {"office": data})



def delete_office(request, office_id):
    cursor = connection.cursor()
    cursor.execute("DELETE FROM forest_office WHERE idforest_office=%s", [office_id])
    return redirect(view_offices)


def view_devices(request):
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM device_register")
    rows = cursor.fetchall()

    devices = []
    for row in rows:
        devices.append({
            'device_id': row[0],
            'address': row[1],
            'latitude': row[2],
            'longitude': row[3],
            'idforest_office': row[4]
        })
    context = animal_presence_count()

    return render(request, "admin_view_device.html", {"devices": devices})


def edit_device(request, device_id):
    cursor = connection.cursor()

    # Fetch device details
    cursor.execute("SELECT * FROM device_register WHERE device_id=%s", [device_id])
    data = cursor.fetchone()

    if request.method == "POST":
        address = request.POST['address']
        latitude = request.POST['latitude']
        longitude = request.POST['longitude']

        # Update device table
        cursor.execute("""
            UPDATE device_register 
            SET address=%s, latitude=%s, longitude=%s
            WHERE device_id=%s
        """, [address, latitude, longitude, device_id])

        return redirect(view_devices)

    return render(request, "edit_device.html", {"device": data})



def delete_device(request, device_id):
    cursor = connection.cursor()
    cursor.execute("DELETE FROM device_register WHERE device_id=%s", [device_id])
    return redirect(view_devices)

# def animal_presence_count(request):
#     cursor = connection.cursor()
#
#     cursor.execute("""
#         SELECT COUNT(*)
#         FROM animal_presence ap
#         JOIN device_register d ON ap.device_id = d.device_id
#         WHERE ap.status=1
#     """)
#     count = cursor.fetchone()[0]
#
#     return render(request,'admin_home.html',{"animal_presence_count": count})



from django.db import connection
from django.shortcuts import render

from django.db import connection
from django.shortcuts import render

def view_animal(request):
    cursor = connection.cursor()

    query = """
        SELECT 
            a.idanimal_presence,
            a.device_id,
            a.date_of_presence,
            a.status,
            d.address,
            d.latitude,
            d.longitude
        FROM animal_presence a
        JOIN device_register d ON a.device_id = d.device_id
    """
    cursor.execute(query)
    rows = cursor.fetchall()

    animals = []
    for row in rows:
        animals.append({
            'idanimal_presence': row[0],
            'device_id': row[1],
            'date_of_presence': row[2],
            'status': row[3],
            'address': row[4],
            'latitude': row[5],
            'longitude': row[6],
        })


    cursor.execute("UPDATE animal_presence SET status = 0 WHERE status = 1")
    connection.commit()

    return render(request, "animal.html", {"animals": animals})# def view_animal(request):
#     cursor = connection.cursor()
#
#     # Fetch all animal alert records
#     cursor.execute("SELECT * FROM animal_presence")
#     rows = cursor.fetchall()
#
#     animals = []
#     for row in rows:
#         animals.append({
#             'animal_presence': row[0],
#             'device_id': row[1],
#             'date_of_presence': row[2],
#             'status': row[3],
#         })
#
#     # After viewing, set status = 0
#     cursor.execute("UPDATE animal_presence SET status = 0 WHERE status = 1")
#     connection.commit()
#
#     return render(request, "animal.html", {"animals": animals})
#
#
# def view_fire(request):
#     cursor = connection.cursor()
#
#     # Fetch all fire alert records
#     cursor.execute("SELECT * FROM fire_presence")
#     rows = cursor.fetchall()
#
#     fire = []
#     for row in rows:
#         fire.append({
#             'id': row[0],
#             'device_id': row[1],
#             'date_of_presence': row[2],
#             'status': row[3],
#         })
#
#     # After viewing, set status = 0
#     cursor.execute("UPDATE fire_presence SET status = 0 WHERE status = 1")
#     connection.commit()
#
#     return render(request, "fire_presence.html", {"fire": fire})
#
#



#
# def dashboard_counts(request):
#     cursor = connection.cursor()
#
#
#     cursor.execute("SELECT COUNT(*) FROM animal_problem")
#     animal_count = cursor.fetchone()[0]
#
#
#     cursor.execute("SELECT COUNT(*) FROM fire_alert")
#     fire_count = cursor.fetchone()[0]
#
#     return {
#         "animal_problem_count": animal_count,
#         "fire_alert_count": fire_count
#     }

def logout(request):
    if request.method == 'POST':
        logout(request)
        return redirect(login)
    return render(request, 'logout.html')

def view_map(request,device_id):
    cursor = connection.cursor()
    cursor.execute("SELECT device_id, address, latitude, longitude FROM device_register WHERE device_id = %s", [device_id])
    device = cursor.fetchone()

    if not device:
        return HttpResponse("Device not found")

    data = {
        "device_id": device[0],
        "address": device[1],
        "latitude": device[2],
        "longitude": device[3]
    }

    return render(request, "view_map.html", data)

def view_problems(request, device_id):
    cursor = connection.cursor()

    cursor.execute("""
          SELECT idanimal_presence, device_id, date_of_presence, status
          FROM animal_presence
          WHERE device_id = %s
          ORDER BY date_of_presence DESC
      """, [device_id])

    problems = cursor.fetchall()

    return render(request, "view_problems.html", {
        "device_id": device_id,
        "problems": problems
    })



   # from transformers import pipeline
#
# # Load GPT-2 text generation pipeline
# generator = pipeline(
#     "text-generation",
#     model="EleutherAI/gpt-neo-1.3B"
# )
#
# def story_view(request):
#     story = None
#
#     if request.method == "POST":
#         prompt = request.POST.get("prompt", "")
#
#         if prompt:
#             result = generator(
#                 prompt,
#                 max_length=1800,      # ~3-4 pages
#                 temperature=0.8,
#                 do_sample=True,
#                 top_k=50,
#                 top_p=0.95
#             )
#             story = result[0]['generated_text']
#
#     return render(request, "story_form.html", {"story": story})

