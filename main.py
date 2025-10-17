from astrbot.api.event import filter, AstrMessageEvent, MessageEventResult
from astrbot.api.star import Context, Star, register
from astrbot.api import logger
from quart import Response, jsonify, request


@register("helloworld", "YourName", "一个简单的 Hello World 插件", "1.0.0")
class MyPlugin(Star):
    def __init__(self, context: Context):
        super().__init__(context)

    async def initialize(self):
        """可选择实现异步的插件初始化方法，当实例化该插件类之后会自动调用该方法。"""
        # 注册一个返回 HTML 页面的 GET 路由
        self.context.register_web_api(
            route="/my-plugin/page",
            view_handler=self.show_html_page,
            methods=["GET"],
            desc="提供一个简单的 HTML 页面"
        )

        # 为同一个处理函数注册 GET 路由
        self.context.register_web_api(
            route="/my-plugin/api",
            view_handler=self.handle_api,
            methods=["GET"],
            desc="一个简单的 JSON API (GET)"
        )

        # 为同一个处理函数注册 POST 路由
        self.context.register_web_api(
            route="/my-plugin/api",
            view_handler=self.handle_api,
            methods=["POST"],
            desc="一个简单的 JSON API (POST)，可以接收 JSON 数据"
        )
        logger.info("MyPlugin 的 Web API 路由已注册")

    async def show_html_page(self):
        """处理 /my-plugin/page 的 GET 请求，返回一个 HTML 页面"""
        html_content = """
        <!DOCTYPE html>
        <html>
        <head>
            <title>插件页面</title>
            <style>
                body { font-family: sans-serif; display: flex; justify-content: center; align-items: center; height: 100vh; margin: 0; }
                div { text-align: center; border: 1px solid #ccc; padding: 2rem; border-radius: 8px; }
            </style>
        </head>
        <body>
            <div>
                <h1>你好，这是一个由插件注册的页面！</h1>
                <p>这个页面展示了通过插件动态注册 Web 端点的能力。</p>
            </div>
        </body>
        </html>
        """
        return Response(html_content, content_type='text/html')

    async def handle_api(self):
        """处理 /my-plugin/api 的 GET 和 POST 请求"""
        if request.method == "GET":
            return jsonify({
                "message": "这是一个 GET 请求的响应",
                "description": "你可以尝试用 POST 方法访问同样的 URL"
            })
        elif request.method == "POST":
            data = await request.get_json()
            return jsonify({
                "message": "这是一个 POST 请求的响应",
                "received_data": data
            })

    async def terminate(self):
        """可选择实现异步的插件销毁方法，当插件被卸载/停用时会调用。"""
        logger.info("MyPlugin terminated.")
