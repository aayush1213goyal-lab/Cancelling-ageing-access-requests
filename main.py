from utils import get_access_token, get_request_approvals_list, close_request_approval
import os
from dotenv import load_dotenv
from datetime import datetime, timedelta
load_dotenv()

def main():
    access_token = get_access_token()
    approvals_list = get_request_approvals_list(access_token)
    days_old = int(os.getenv("DAYS_OLD", "1"))
    print(f"Total approvals retrieved: {len(approvals_list)}")
    request_reject_list = []
    for approval in approvals_list:
        created_date = approval.get( 'requestCreated')
        if created_date:
            created_datetime = datetime.strptime(created_date, "%Y-%m-%dT%H:%M:%S.%fZ")
            if created_datetime < datetime.utcnow() - timedelta(days=days_old):
                request_reject_list.append({"Approval ID": approval.get('accessRequestId'), "Created Date": created_date})
                print(f"Approval ID: {approval.get('accessRequestId')}, Created Date: {created_date}")
                close_request_response = close_request_approval(access_token, approval.get('accessRequestId'))
                print(f"Close Request Response for Approval ID {approval.get('accessRequestId')}: {close_request_response}")
    print(f"Number of approvals older than {days_old} days: {len(request_reject_list)}")
    

if __name__ == "__main__":
    main()