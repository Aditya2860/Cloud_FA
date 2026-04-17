from database import db
from datetime import datetime

# ================= WORKER MODELS ===============================
class Worker(db.Document):
    meta = {'collection': 'worker'}
    
    # Internal ID is generated automatically in MongoDB (as _id / id), 
    # but we map our fields directly.
    google_id = db.StringField(max_length=200, null=True)

    # signup fields
    name = db.StringField(max_length=80, required=True)
    password = db.StringField(max_length=128, required=True)
    phone_no = db.StringField(max_length=20)

    # post-signup profile fields
    email = db.StringField(max_length=128, unique=True, required=True)
    gender = db.StringField(max_length=15, null=True)
    dob = db.DateTimeField(null=True)
    address = db.StringField(max_length=256, null=True)
    languages = db.StringField(max_length=100, null=True)

    is_password_set = db.BooleanField(default=True)

    # KYC documents
    profile_photo = db.StringField(max_length=200, null=True)
    aadhar_card = db.StringField(max_length=200, null=True)
    pan_card = db.StringField(max_length=200, null=True)
    resume = db.StringField(max_length=200, null=True)

    kyc_status = db.StringField(max_length=20, default="pending")
    created_at = db.DateTimeField(default=datetime.utcnow)

    @property
    def worker_id(self):
        return str(self.id)


class WorkExperience(db.Document):
    meta = {'collection': 'work_experience'}

    worker_id = db.ReferenceField(Worker, required=True, reverse_delete_rule=db.CASCADE)

    job_title = db.StringField(max_length=100, required=True)
    company_name = db.StringField(max_length=120, required=True)
    location = db.StringField(max_length=100)
    start_date = db.DateTimeField()
    end_date = db.DateTimeField(null=True)  # NULL = Present
    description = db.StringField(null=True)


class Certification(db.Document):
    meta = {'collection': 'certification'}

    worker_id = db.ReferenceField(Worker, required=True, reverse_delete_rule=db.CASCADE)

    title = db.StringField(max_length=120, required=True)
    issuer = db.StringField(max_length=120)
    valid_till = db.DateTimeField(null=True)
    certificate_file = db.StringField(max_length=200)  # PDF/Image path


class Education(db.Document):
    meta = {'collection': 'education'}

    worker_id = db.ReferenceField(Worker, required=True, reverse_delete_rule=db.CASCADE)

    degree = db.StringField(max_length=120, required=True)   # e.g. SSC, HSC, Diploma
    institution = db.StringField(max_length=200, required=True)
    board_university = db.StringField(max_length=120, null=True)
    year_of_passing = db.IntField(null=True)
    grade = db.StringField(max_length=50, null=True)



# ================= COMPANY MODELS ===============================
class Company(db.Document):
    meta = {'collection': 'company'}

    # ---------- AUTH / BASIC ----------
    company_name = db.StringField(max_length=150, required=True)
    email = db.StringField(max_length=120, unique=True, required=True)
    password = db.StringField(max_length=128, required=True)
    google_id = db.StringField(max_length=255, null=True)
    is_password_set = db.BooleanField(default=True)

    # ---------- PROFILE HEADER ----------
    company_category = db.StringField(max_length=120, null=True)     # Manufacturing & Production
    company_size = db.StringField(max_length=50, null=True)          # 150–200 employees
    company_city = db.StringField(max_length=120, null=True)         # Mumbai

    # ---------- COMPANY INFORMATION ----------   
    founded_year = db.IntField(null=True)              # 2010
    gst_number = db.StringField(max_length=20, null=True)
    phone = db.StringField(max_length=20, null=True)
    website = db.StringField(max_length=150, null=True)
    address = db.StringField(max_length=255, null=True)

    contact_person = db.StringField(max_length=120, null=True)
    contact_designation = db.StringField(max_length=80, null=True)
    
    created_at = db.DateTimeField(default=datetime.utcnow)

    @property
    def company_id(self):
        return str(self.id)


# ================= JOB POST MODEL ===============================
class JobPost(db.Document):
    meta = {'collection': 'job_post'}

    company_id = db.ReferenceField(Company, required=True, reverse_delete_rule=db.CASCADE)
    
    job_title = db.StringField(max_length=120, required=True)
    job_type = db.StringField(max_length=120, required=True)
    city = db.StringField(max_length=120, required=True)
    specific_location = db.StringField(max_length=128, required=True)
    shift = db.StringField(max_length=50, required=True)
    job_start_time = db.StringField(required=True) # Changed from Time to String for easier MongoDB storage
    job_end_time = db.StringField(required=True) 
    job_opening_no = db.IntField(required=True)      
    salary = db.StringField(max_length=50, required=True)
    description = db.StringField(required=True) 
    job_contact = db.StringField(max_length=28, required=True)
    created_at = db.DateTimeField(default=datetime.utcnow)
    status = db.StringField(max_length=20, default="Active")

    @property
    def job_id(self):
        return str(self.id)

    @property
    def company(self):
        return self.company_id


class Application(db.Document):
    meta = {'collection': 'application'}

    job_id = db.ReferenceField(JobPost, required=True, reverse_delete_rule=db.CASCADE)
    worker_id = db.ReferenceField(Worker, required=True, reverse_delete_rule=db.CASCADE)

    applicant_name = db.StringField(max_length=80, required=True)
    applicant_email = db.StringField(max_length=120, null=True)
    applicant_phone = db.StringField(max_length=20, required=True)
    applicant_age = db.IntField(required=True)
    applicant_gender = db.StringField(max_length=20, required=True)
    applicant_skill = db.StringField(max_length=120, required=True)
    applicant_location = db.StringField(max_length=120, required=True)
    applicant_status = db.StringField(max_length=20, required=True, default="pending")
    application_date = db.DateTimeField(required=True, default=datetime.utcnow)

    aadhar_card = db.StringField(max_length=200, null=True)
    pan_card = db.StringField(max_length=200, null=True)
    resume = db.StringField(max_length=200, null=True)

    @property
    def application_id(self):
        return str(self.id)

    @property
    def job(self):
        return self.job_id

    @property
    def worker(self):
        return self.worker_id


class sellitem(db.Document):
    meta = {'collection': 'sell_item'}
    
    company_id = db.ReferenceField(Company, reverse_delete_rule=db.CASCADE)

    sell_name = db.StringField(max_length=80, required=True) 
    sell_price = db.FloatField(required=True)
    sell_quantity = db.IntField(required=True)
    sell_description = db.StringField(required=True)                      
    sell_image = db.StringField(null=True)  # Made optional for now
    sell_category = db.StringField(max_length=80, null=True)  # Category field     

    created_at = db.DateTimeField(required=True, default=datetime.utcnow)

    @property
    def sell_id(self):
        return str(self.id)

    @property
    def company(self):
        return self.company_id


class TradeRequest(db.Document):
    meta = {'collection': 'trade_request'}

    sell_id = db.ReferenceField(sellitem, required=True, reverse_delete_rule=db.CASCADE)

    buyer_id = db.StringField(required=True) # Changed from IntField to handle MongoDB ids which are string-like ObjectIds
    buyer_type = db.StringField(max_length=20, required=True)  
    # "worker" or "company"

    quantity = db.IntField(required=True)
    expected_price = db.FloatField(null=True)
    message = db.StringField(null=True)

    status = db.StringField(max_length=20, default="pending")
    created_at = db.DateTimeField(default=datetime.utcnow)

    @property
    def sell(self):
        return self.sell_id
    
    @property
    def trade_id(self):
        return str(self.id)
    
    @property
    def buyer_name(self):
        if self.buyer_type == "worker":
            worker = Worker.objects(id=self.buyer_id).first()
            return worker.name if worker else "Unknown Worker"
        else:
            company = Company.objects(id=self.buyer_id).first()
            return company.company_name if company else "Unknown Company"
